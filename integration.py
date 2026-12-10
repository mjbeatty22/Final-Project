"""Deterministic bridge between the existing Walmart and Meridian engines."""
from __future__ import annotations

import importlib.util
import math
import sys
from pathlib import Path

from src.three_statement import load_model_inputs, run_scenario
from src.wmt_dcf import calculate_wacc, dcf_enterprise_value, enterprise_to_equity_bridge, forecast_fcff

_path = Path(__file__).resolve().parent / "meridian_portfolio" / "src" / "backtest.py"
_spec = importlib.util.spec_from_file_location("meridian_backtest_integration", _path)
portfolio = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = portfolio
_spec.loader.exec_module(portfolio)


def corporate_cases(wacc_inputs: dict, growth: float, bridge: dict, market_price: float, margin_shift: float = 0.0) -> dict:
    """Apply the same operating margin change to existing Base/Bull/Bear inputs."""
    numbers = list(wacc_inputs.values()) + list(bridge.values()) + [growth, market_price, margin_shift]
    if any(not isinstance(x, (int, float)) or isinstance(x, bool) or not math.isfinite(x) for x in numbers):
        raise ValueError("Inputs must be finite numbers.")
    if market_price <= 0 or not 0 <= wacc_inputs["tax_rate"] < 1 or growth <= -1:
        raise ValueError("Price, tax or terminal growth is invalid.")
    if any(bridge[k] < 0 for k in bridge):
        raise ValueError("Bridge entries must be nonnegative; shares must be positive.")
    wacc = calculate_wacc(wacc_inputs)["wacc"]
    model = load_model_inputs()
    cases = {}
    for name in ("Base", "Bull", "Bear"):
        for segment in model["scenarios"][name]["gross_margin"]:
            model["scenarios"][name]["gross_margin"][segment] += margin_shift
            if not 0 <= model["scenarios"][name]["gross_margin"][segment] <= 1:
                raise ValueError("Gross margins must be between zero and 100%.")
        forecast = run_scenario(model, name)
        fcff = forecast_fcff(forecast, wacc_inputs["tax_rate"], model["opening_balance_sheet"])
        ev = dcf_enterprise_value(fcff, wacc, growth)
        equity = enterprise_to_equity_bridge(ev["enterprise_value"], bridge)
        cases[name] = {"forecast": forecast, "fcff": fcff, "dcf": ev, "bridge": equity,
                       "gap": equity["value_per_share"] / market_price - 1}
    return {"wacc": wacc, "cases": cases}


def transmit_downside(bear_value: float, price: float, ivv_wmt_weight: float, portfolio_ivv_weight: float) -> dict:
    """Single-period contribution; no annualization, covariance or return forecast."""
    values = (bear_value, price, ivv_wmt_weight, portfolio_ivv_weight)
    if any(not math.isfinite(x) for x in values) or bear_value < 0 or price <= 0:
        raise ValueError("A nonnegative bear value and positive price are required.")
    if not 0 <= ivv_wmt_weight <= 1 or not 0 <= portfolio_ivv_weight <= 1:
        raise ValueError("Exposure weights must be between 0 and 1.")
    shock = bear_value / price - 1
    return {"wmt_price_shock": shock, "ivv_contribution": ivv_wmt_weight * shock,
            "portfolio_contribution": portfolio_ivv_weight * ivv_wmt_weight * shock}


def committee_decision(rules: list[dict], valuation_gap: float | None, evidence_ready: bool,
                       contribution: float | None, risk_review_limit: float = .005) -> dict:
    """A hard failure always blocks allocation; missing evidence always blocks approval."""
    failed = [r["Rule"] for r in rules if r["Verdict"] == "FAIL"]
    unresolved = [r["Rule"] for r in rules if r["Verdict"] == "REVIEW"]
    attractive = valuation_gap is not None and valuation_gap > 0
    if not math.isfinite(risk_review_limit) or risk_review_limit < 0:
        raise ValueError("Scenario review threshold must be finite and nonnegative.")
    if failed:
        system, action = "REVISE", "Do not allocate to this candidate; correct or obtain an authorized exception for the failed rule."
    elif contribution is not None and contribution < -risk_review_limit:
        system, action = "REVISE", "Defer allocation and review the modeled Walmart contribution against the illustrative risk threshold."
    elif not evidence_ready or unresolved or contribution is None:
        system, action = "DEFER", "Defer allocation pending sourced evidence, resolved mandate terms and human approval."
    else:
        system, action = "APPROVE", "Candidate passes these model gates; submit to Mark for an investment decision."
    return {"system": system, "action": action, "failures": failed, "unresolved": unresolved,
            "contradiction": bool(attractive and (failed or unresolved or not evidence_ready)),
            "conditions": "Verify inputs and exposure dates, define unresolved mandate terms and secure Mark's approval.",
            "reversal_triggers": "Reassess for new valuation evidence, material exposure changes, a mandate breach, stale data or adverse scenario results."}
