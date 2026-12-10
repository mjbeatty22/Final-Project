# Validation and AI Use — Working Record

**AI use:** OpenAI Codex, identified as GPT-6 in the current development environment, assisted with integration, coding, financial-methodology discussion, tests, validation and documentation. Earlier Project 2 Codex interactions did not expose a model version. On 2026-12-10, Mark used Purdue GenAI Studio `gemma4:26b-a4b` for the manual committee review; no additional model version was provided. Mark must confirm this disclosure and any unrecorded tools before submission.

**Ownership and purpose:** The analysis and final investment decision are Mark's, subject to his review and approval. This project is educational and is not investment advice. Mark must approve this statement and the final decision before submission.

## 1. System Architecture

`integrated_app.py` presents the committee dashboard. Walmart's `src/three_statement.py` and `src/wmt_dcf.py` calculate operating forecasts, FCFF, WACC, enterprise value and the equity bridge; `meridian_portfolio/src/backtest.py` supplies portfolio weights, risk, costs and mandate screens. `integration.py::corporate_cases`, `transmit_downside` and `committee_decision` connect the engines. `ai_committee.py` supplies a separate qualitative review and validation layer. The deterministic mandate screen has precedence over AI. Corporate-to-portfolio transmission is currently a hypothetical one-period sensitivity; the app's sourced-valuation evidence gate is closed.

## 2. Project Reuse

Project 1's Walmart forecast, FCFF, WACC, DCF, bridge, scenario and historical modules, registries and tests were reused. Project 2's Meridian portfolio backtest, mandate screens, data, momentum signal and tests were retained; the new dashboard invokes the existing portfolio engine under an isolated module name to avoid the projects' `src` import collision. Repairs included reading opening working capital from model inputs, modeling weight drift between annual rebalances, using drifted pre-trade weights for turnover, constraining later grid-search turnover, correcting initial-loss drawdown, and marking unevidenced liquidity/exemptions REVIEW. These changes address identified calculation and evidence weaknesses; historical experiment records were not rewritten. See [reuse inventory](reuse-inventory.md) and [integration plan](integration-plan.md) for original paths, functions and reasons. Standalone apps remain available.

## 3. Data Sources

- Walmart [FY2026 Form 10-K](https://www.sec.gov/Archives/edgar/data/104169/000010416926000055/wmt-20260131.htm), fiscal year ended 2026-01-31 and filed 2026-03-13, supplies FY2024–FY2026 income and cash-flow history and FY2025–FY2026 balance sheets; [FY2025 Form 10-K](https://www.sec.gov/Archives/edgar/data/104169/000010416925000021/wmt-20250131.htm), filed 2025-03-14, supplies the FY2024 comparative balance sheet. Units are USD millions except per-share items; sources and locators are in [evidence registry](../data/evidence_registry.json). Filing retrieval dates are **unavailable** in that registry; Mark must supply documented retrieval dates if required. The identified FY2027 Q2 filing was not extracted into the historical database.
- [Fund sources](../meridian_portfolio/data/fund_sources.md): Yahoo Finance monthly adjusted closes for SGOV, IEI, SPIB and IVV, October 2021–September 2026, downloaded 2026-10-22. Adjusted prices incorporate distributions and splits; monthly returns are price changes. Data lack vendor publication and vintage timestamps. The modeled out-of-sample period is November 2024–September 2026; hindsight-free availability cannot be fully verified from date labels alone.
- [Lab 13 mandate source](../meridian_portfolio/data/mandate_source.md) is a local case transcription; its original case date and external URL are **unavailable**. Mark must provide the original course source if required. The actual WMT valuation date, current WMT price and bridge, dated WMT weight in IVV, point-in-time CPI and representative mandate benchmark series remain **unavailable**. Hypothetical prices, capital values and fund weights are not sourced observations.

## 4. Financial Methodology

FCFF = EBIT × (1 − normalized tax rate) + depreciation − capital expenditure − change in operating working capital. WACC blends cost of equity (risk-free rate + beta × equity risk premium) and after-tax borrowing cost using market-value weights. The five forecast cash flows and terminal value `FCFF5 × (1 + g) / (WACC − g)` are discounted at WACC. Enterprise value plus excess cash less debt-like claims yields equity value; dividing USD millions by diluted shares in millions yields USD/share. End-of-year timing and bridge classifications are assumptions; sourced current inputs are missing.

The portfolio compares equal weight, approximate risk parity and a five-percentage-point minimum-volatility grid. The grid uses a 6.5% teaching return threshold, not an approved CPI-linked objective or a specified mandate optimizer target. Expected annual return = mean monthly return × 12; annualized volatility = monthly sample standard deviation × √12; realized Sharpe uses SGOV as the risk-free proxy. Between annual rebalances, weights drift. Subsequent one-way turnover = half the sum of absolute differences from drifted weights; modeled cost = turnover × one-way basis points / 10,000. Initial funding is modeled separately. The 60% IVV / 40% SPIB benchmark is a proxy for, not the same as, the mandate's global-equity / U.S. investment-grade benchmark. Rule-by-rule screens distinguish PASS, FAIL and REVIEW; an unresolved rule is not a pass. [Methodology](integrated-methodology.md); [mandate](../meridian_portfolio/data/mandate_source.md).

## 5. Integration Methodology

`transmit_downside` passes the Bear DCF per-share price shock `(Bear value / WMT price − 1)` into a one-period exposure sensitivity: portfolio IVV weight × WMT weight within IVV × WMT shock. This represents the isolated contribution from an assumed constituent exposure; it is not a full portfolio loss, annualized return or prediction that Walmart and IVV have the same expected return. Other stocks, interactions, fees and correlated market moves are omitted. A real use requires dated, sourced, consistent inputs and must avoid adding the same shock twice. Current scenario price and constituent weight are hypothetical, and the function does not enforce source, currency or date metadata end-to-end.

## 6. Validation

On 2026-12-10, an isolated installation succeeded after network permission; the root suite returned **58 passed, 1 skipped**, and the Meridian suite **11 passed**. Streamlit started and returned HTTP 200; automated UI tests covered scenario controls, reset and an invalid price. The skipped DCF test lacks an independently published expected-answer set. The detailed executed test register, including ID, purpose, input, expected and actual results, severity and corrective action, is retained below under **Integrated committee application validation**. JUnit output is at `outputs/committee-validation-junit.xml` and `meridian_portfolio/outputs/committee-validation-junit.xml`.

Documented failed checks include an unsourced date-matched price accepted by the price helper and contradictory AI prose accepted despite a structured mandate FAIL. Currency/date metadata are not enforced end-to-end. Earlier test failures and repairs included an invalid non-positive-semidefinite correlation stress, now rejected and tested separately, and a UI test that selected the wrong button after interface changes, corrected to select by label. The initial sandboxed clean install could not reach PyPI; the permitted network install succeeded. A real Purdue API call was not tested. No software pass establishes economic validity or future results.

## 7. Cross-Component Test

In executed test `test_i01_real_conflicting_signal_and_mandate_failure`, a hypothetical $1 WMT price produced positive DCF upside, while the test injected 30% turnover into a portfolio result against the 25% annual cap. Expected: the mandate failure cannot be overridden. Actual: the mandate screen returned FAIL, the contradiction flag was true, and the decision engine returned **REVISE** and do-not-allocate. This is a controlled test, not a live portfolio recommendation. Another executed test rejected missing/invalid shared inputs and a stale date in the standalone price helper; date validation is not yet enforced throughout the integrated adapter.

## 8. Locked Changed-Input Record

The independently authored prediction was committed before execution at [commit 2f20e47a776387cabfac79b3eb31469f1fe063ff](https://github.com/mjbeatty22/Final-Project/commit/2f20e47a776387cabfac79b3eb31469f1fe063ff). The committed prediction was verified against the local record. The complete original prediction, unchanged, is:

> Experiment title: What happens when the hypothetical risk-free rate changes from 4.0% to 5.1%?  
> Date and time: 12:33 AM on 12/10/2026  
> Baseline input: 4.0% risk-free rate  
> Changed input: 5.1% risk-free rate  
> Units: 1.1 percentage points, or 110 basis points  
> Human-authored AI-off prediction: I think the WACC increasing will decrease the share price.  
> Expected corporate valuation direction: decrease  
> Expected investment input direction: decrease  
> Expected portfolio allocation direction: decrease  
> Expected return direction: decrease  
> Expected risk direction: increase  
> Expected mandate compliance: no change  
> Expected committee decision effect: no change  
> Financial reasoning: I expect these reasonings because in another class, when evaluating Costco's share price and adjusting the WACC, the share price would decrease when the WACC would increase. This is the reasoning for my predictions.

Executed 2026-12-10 with only the hypothetical risk-free input changed: WACC rose 8.5254% to 9.5254%; Base value fell $22.7538 to $18.5463/share; Bear value fell $12.1862 to $9.4813; the shared WMT shock moved −87.8138% to −90.5187%, and isolated portfolio contribution −0.4391% to −0.4526%. These changes supported the valuation and investment-input directions. Each fund weight remained 25%; estimated return remained 6.4088% and annualized risk 5.8545%, so the predicted changes to allocation, return and risk were not supported. Mandate screen remained 2 PASS / 6 REVIEW / 0 FAIL and the system remained DEFER, consistent with the predicted no-change direction. Equal weight and historical ETF estimates do not consume the WMT shock; it is a separate stress. An annualized valuation-implied return was not calculated. Full values, costs, source hashes and decision text are in the [executed JSON](../outputs/capstone_locked_experiment_2026-12-10.json) and [locked record](locked-changed-input-record.md). A separate results commit was not created in the available workspace; Mark must provide a Git checkout or commit the results separately. Mark's final interpretation remains pending.

## 9. Generative AI Component

`ai_committee.py::request_purdue_analysis` uses Purdue's documented `GET https://genai.rcac.purdue.edu/api/models` and `POST https://genai.rcac.purdue.edu/api/chat/completions` with bearer `GENAI_API_KEY`; model IDs are selected from the key owner's returned list. No live API success is recorded. Manual interaction used Purdue `gemma4:26b-a4b`; the exact prompt and actual response are in [AI challenge record](ai-challenge-record.md), and the prompt file is [here](../what%20to%20put%20into%20Purdue%20GenAI%20Studio.txt).

`build_prompt` includes financial outputs, assumptions, source IDs/dates, mandate screens, scenario narratives and missing-evidence warnings. `validate_response` requires action proposal, supporting IDs, contradictory evidence, challenged assumptions, unresolved questions, conditions, reversal triggers, reliability concerns, proposed decision, mandate status and evidence status. It rejects malformed schema, unknown IDs, numeric prose and specified deterministic conflicts; validation is heuristic and cannot establish semantic truth or source support. An invalid, stale or unreviewed response leaves the recommendation provisional; a human-reviewed qualitative concern may make the decision more conservative, never override binding rules. The exact prompt, unedited pasted response, model/date, validation and human disposition can be downloaded as a JSON audit record. See [manual fallback and security protocol](ai-committee-protocol.md). Mark must supply credentials privately and document a genuine API test if that route is required.

## 10. AI Use Log

The historical [Meridian AI-use log](../meridian_portfolio/docs/ai-use-log.md) lists eight separate 2026-11-23 Codex interactions covering prototype, course-source reconciliation, momentum, stress tests, locked-cost experiment, committee framework, interface and documentation; model versions were not exposed, each has documented outputs, and Mark's validation and disposition remain pending. The original Walmart `AI-001` entry below identifies forecast-driver advice; its date, model version and human decision are unavailable in the source registry. Mark must supply missing dates or dispositions if required. The following are the material subsequent interactions supported by this session and files:

| Date | Tool and exposed model | Task and output | Validation and human disposition |
| --- | --- | --- | --- |
| 2026-12-09 | OpenAI Codex, GPT-6 per development environment | Inspect projects; integration plan and reuse inventory | Source-file review; initial plan approved by Mark through subsequent implementation request. |
| 2026-12-09 | OpenAI Codex, GPT-6 | Integrate engines, dashboard, and AI-gated workflow | Tests and UI checks in [integration validation](integration-validation.md); Mark's implementation acceptance is not separately recorded. |
| 2026-12-10 | OpenAI Codex, GPT-6 | Verify locked prediction commit and execute one-input experiment; output and comparison | Exact commit content checked; machine-readable output recorded; Mark's final interpretation pending. |
| 2026-12-10 | OpenAI Codex, GPT-6 | Independent test suite, contradiction fixture and validation register | Clean-environment results and two identified failures recorded below; Mark's disposition pending. |
| 2026-12-10 | Purdue GenAI Studio, `gemma4:26b-a4b`; additional version unavailable | Manual qualitative committee response to exact saved prompt | JSON and source IDs checked; claims challenged; Mark selected **Accept** and supplied reasoning in [challenge record](ai-challenge-record.md). |
| 2026-12-10 | OpenAI Codex, GPT-6 | Draft decision memo and consolidate this working record | Cross-checked against local source records; Mark's review and final disposition pending. |

These are the interactions documented in available records, not a claim that no others occurred. Mark must identify any missing material interactions and confirm all disclosures.

## 11. AI Challenge Record

The actual `gemma4:26b-a4b` response and exact prompt are preserved in full in [AI challenge record](ai-challenge-record.md). The challenged original claims were: “Historical revenue trends conflict with the lack of a current valuation anchor,” and “Portfolio backtest results fail to satisfy the full horizon required by the mandate.” The first is more accurately described as missing valuation evidence, not necessarily a conflict; the short backtest cannot establish horizon compliance, but does not prove a breach. The AI also proposed monitoring a breach of an undefined loss threshold; the mandate states a 10% loss condition but leaves the calculation and breach response undefined. Mark selected **Accept** because agreement between both AIs increased his confidence. Agreement is not independent verification. The actual response proposed DEFER; neither the challenge nor acceptance clears the evidence or mandate gates. No personal approval of a capital allocation is recorded.

## 12. Limitations

The system cannot establish current intrinsic value, actual IVV WMT exposure, a full portfolio stress, long-horizon mandate compliance or future performance from its current evidence. The out-of-sample history is 23 months, shorter than the five-year objective and seven-year horizon. Forecast, discount-rate, terminal-growth and price assumptions drive illustrative valuation; historic covariance and simplified trading costs may not predict realized outcomes. The mandate's calendar-loss measure, response and optimizer target are unresolved; ETF liquidity and exemption evidence must be verified. AI source-ID and lexical checks cannot prove claims and may miss contradictions. Software execution and reproducible arithmetic do not validate an investment strategy.

## 13. Final System Assessment

**DEFER** for investment committee decision use. Supporting evidence: source-backed current valuation and exposure are missing; mandate screens include unresolved rules; the historical record is short; source and AI semantic controls failed targeted checks; and a real Purdue API call is unverified. The tested constraint gate and reproducible calculations are useful research evidence, but insufficient for approval. Before reassessment, source and date the inputs, repair and retest provenance and contradiction controls, resolve mandate terms and liquidity, validate the actual benchmark and costs, conduct human financial review, and obtain Mark's final approval. Mark must confirm the AI disclosure, fill the unavailable history and source metadata where required, and provide his final investment and system decisions.

---

## Preserved chronological validation and AI-use history

The following entries preserve the state and dates recorded at the time; subsequent updates supersede earlier pending statuses. The timestamp below is historical and is not the latest integrated validation run.

## AI challenge preparation — 2026-12-10

`docs/ai-challenge-record.md` contains a dashboard-generated exact prompt and the pending review fields. The Purdue key was not configured in the current process, so no live API call or actual AI response was obtained. The challenge, claim evaluation, disposition and human approval remain **incomplete**. Existing mock responses and prior automated tests are not represented as actual AI interactions.

**Subsequent update:** Mark supplied a response in chat. Its JSON passed the local schema/source-ID/decision-status checks against the saved prompt's evidence packet. The challenge record preserves it and proposes **Modify** because some language conflates missing evidence with a contradiction or a mandate breach. Provider, model, actual interaction date, confirmation that this was the response to the saved prompt, and Mark's own review and reasoning remain pending. The prior preparation paragraph describes the state before the response was supplied.

**Metadata update:** Mark confirmed he copied the prepared prompt into Purdue GenAI Studio and used `gemma4:26b-a4b`. He clarified that the follow-up text was a suggested question. Interaction date and Mark's review, disposition and reasoning remain pending.

**Disposition update:** Mark selected **Accept**. His independent reasoning and interaction date remain pending; final human approval is not yet recorded.

**Human review completed:** Mark accepted the AI response, explaining: “I accept it because both AI's agree with each other, making me feel more confident about what is written.” He reported the interaction date as 2026-12-10. Agreement between AI systems does not independently verify their claims; the source and mandate limitations and the DEFER decision remain in effect.

## Integrated committee application validation — 2026-12-10

**Conclusion: not sufficiently reliable for an investment committee allocation decision.** This is a local educational scenario workbench. The deterministic failure gate passed a deliberately conflicting test, but current valuation and IVV exposure are hypothetical; key mandate terms and liquidity evidence remain unresolved; and the controls below have material deficiencies. Software tests establish specified behavior on tested examples, not the financial correctness of assumptions or future investment success. Historical validation material below is preserved as a separate earlier record.

Execution: a new `.validation_venv` was created and `pip install -r requirements.txt` succeeded after network access was permitted. In that environment, root `python -m pytest -q -p no:cacheprovider --junitxml=outputs/committee-validation-junit.xml` returned **58 passed, 1 skipped**; Meridian's independent suite returned **11 passed**. The skip is an existing DCF test without a published expected-answer set. The README's integrated Streamlit command started on port 8521 and returned HTTP 200. The suite includes the Streamlit AppTest interaction paths. JUnit files are local in root and Meridian `outputs/`. Severity expresses remaining risk if a finding fails or is incomplete; an individual arithmetic PASS is not an overall financial validation.

### Test register

| ID | Purpose and input | Expected result | Actual result / status | Severity and action |
| --- | --- | --- | --- | --- |
| C01 | DCF: five $100m FCFFs, 10% WACC, 3% growth; independent discounted explicit and terminal formula | EV matches independently calculated sum | **PASS**, `test_c01_known_answer_dcf_and_c02_bridge_units` | High if wrong; synthetic case only. Obtain an external published reference case. |
| C02 | Equity bridge: $1,000m EV, $50m cash, $230m total claims, 10m shares | $820m equity, $82/share | **PASS**, same executed test | High if wrong. Assumes inputs are consistently USD millions and shares millions; no runtime currency metadata validation. |
| C03 | WACC/terminal boundary: 3% WACC equals 3% growth | Reject | **PASS**, `test_c03_invalid_terminal_and_c04_sensitivity` | High; invalid boundary blocked. Existing WACC market-weight arithmetic also passed in `test_wacc_uses_market_value_weights`. |
| C04 | Sensitivity: WACC 9% versus 10%, growth 2% versus 3%, positive synthetic FCFF | Higher WACC lowers EV; higher growth increases EV | **PASS**, same test | Medium; directional synthetic check, not parameter validation. |
| C05 | Base/Bull/Bear forecast with opening model data | Five yearly balance sheet, cash flow, debt, PP&E and equity checks within tolerance | **PASS**, `test_c05_statement_consistency` | High; arithmetic reconciliation does not validate economic assumptions. |
| C06 | Currency/units control: bridge receives bare numeric inputs without metadata | Detect wrong currency or unit scale | **FAIL / design gap**: C02 confirms arithmetic only; no runtime currency/unit metadata is passed to the bridge or transmission function | High. Add typed currency/unit metadata and reject inconsistent data before sourced use. |
| C07 | Market-price provenance: `require_current_market_price` receives positive price and matching date but no source | Reject an unsourced price | **FAIL**: direct probe returned 100 instead of rejecting it | High. Require and validate source and availability evidence in the sourced-data gate. The integrated demonstration remains hypothetical and its evidence gate is closed. |
| P01 | Equal-weight backtest; positive weights, sum, 3% candidate reserve, rebalance turnover and 25bp one-way cost | Weights sum to one; nonnegative; modeled reserve and turnover pass numerical thresholds; cost = turnover × 0.0025 | **PASS**, `test_p01_weights_turnover_cost_and_reserve` | High. Reserve eligibility remains REVIEW; numerical fund weight does not prove qualifying liquidity. |
| P02 | 36-month samples, equal-weight means/covariance, IVV/SPIB benchmark | Expected return and annualized volatility match independently recomputed formulas; proxy benchmark arithmetic agrees | **PASS**, `test_p02_estimates_benchmark_and_reproducibility` | High. Actual mandate benchmark is global equity / broad investment-grade bonds, not this proxy. |
| P03 | Multiply future prices from first out-of-sample period onward by 1.5; compare first risk-parity target | First target unchanged | **PASS**, `test_p03_future_prices_do_not_change_first_decision` | High. Demonstrates row-index isolation, not historical publication or vintage availability. Momentum future-row mutation also passed in Meridian `test_12_1_momentum_uses_only_predecision_prices`. |
| P04 | Inject zero reserve-eligible weight and 30% rebalance turnover | Both mandate screens FAIL | **PASS**, `test_p04_reserve_failure_and_turnover_failure` | Critical if overridden. Eligibility and live implementation still require independent evidence. |
| P05 | Constrained search, volatility stress and invalid correlation; existing Meridian tests | Constrained outputs report unresolved rules; volatility stress increases estimated risk; non-PSD stress stops | **PASS**, Meridian suite | High. The 5% grid, 6.5% return proxy, turnover approximation and unapproved optimization target remain limitations. |
| P06 | Rebalance cost and drift model under synthetic or historical backtest | Turnover and costs align with implemented convention | **PASS** for formula in P01, **NOT VERIFIED** for exact post-cost trade sizing and operational execution | High. Verify transaction accounting, spreads and initial-funding treatment against a separately reconciled ledger. |
| I01 | Conflicting signals: hypothetical DCF calculated using $1 market price produces positive upside; inject 30% annual rebalance turnover into an actual portfolio result; screen mandate and call decision engine | Detect turnover FAIL and valuation contradiction; block allocation, return REVISE | **PASS**, `test_i01_real_conflicting_signal_and_mandate_failure`: positive gap, FAIL, contradiction true, REVISE, do-not-allocate action | Critical. Synthetic conflict validates the deterministic path, not a live trade or whole-browser mandate scenario. |
| I02 | Missing bear value, zero price and stale market-price date; missing evidence | Reject invalid/stale values and return DEFER without evidence | **PASS**, `test_i02_missing_invalid_stale_shared_input` for tested paths | High. The actual integration adapter has no date/availability metadata, so this helper test does not prove end-to-end stale-data protection. |
| I03 | Compare corporate WACC cases and feed Bear DCF to 2% IVV holding and 25% portfolio exposure | Portfolio contribution recalculates as shock × 0.02 × 0.25 | **PASS**, `test_i03_transmission_is_single_period_and_recalculates` | High. Input weights and price are hypothetical; dates and source provenance are not validated in this numeric function. |
| I04 | Shared-input units and horizon: intrinsic price/share, weights as decimal fractions, instantaneous shock | No annualization or mistaken equity expected-return substitution | **PASS** for numeric identity and documented single-period label in I03; **NOT VERIFIED** for automatic date/horizon compatibility | High. Introduce typed as-of/availability dates, units and horizon checks before sourced inputs can affect decisions. |
| I05 | Dashboard invalid price and missing valuation example | Show unavailable/error and prevent approval | **PASS**, `test_dashboard_hypothetical_scenario_invalid_input_and_reset` and existing missing-evidence test | High. Sourced valuation and dated holdings are unavailable; current gate remains closed. |
| A01 | Valid JSON schema and known source ID, exact audit record | Accept structured output and retain exact prompt/response | **PASS**, `test_valid_json_and_exact_record` | High. Schema validity does not prove source supports a statement. |
| A02 | Invalid JSON, missing fields, missing/fabricated source IDs, numeric prose | Reject | **PASS**, `test_invalid_json_or_schema_fails` and `test_unsupported_number_missing_source_and_empty_evidence` | High. Numeric-word and semantic detection are heuristic and not exhaustive. |
| A03 | FAIL mandate with AI claiming PASS or requesting APPROVE; explicit known contradiction | Reject both | **PASS**, `test_mandate_override_and_inconsistent_claims_fail` | Critical. Structured deterministic gate prevents AI approval of known failure. |
| A04 | FAIL mandate with narrative `The portfolio satisfies the mandate.` | Detect contradiction and reject | **FAIL**: direct probe accepted the paraphrase while structured mandate status was FAIL | High. Add broader evidence-bound contradiction controls; require substantive human verification. Do not treat lexical validation as semantic correctness. |
| A05 | Simulated Purdue network outage, then pasted schema-valid fixture | Error for API; manual validator and audit record remain usable; human review pending | **PASS**, `test_a01_api_failure_and_manual_fallback` | High. Mocked outage and synthetic response; no live Purdue request or real AI output was tested. |
| A06 | Manual invalid JSON via Streamlit; response verification and human gate | Reject and keep recommendation incomplete | **PASS**, `test_manual_ai_invalid_response_keeps_recommendation_provisional` | High. A valid real provider response and named human acceptance were not tested. |
| UI01 | Fresh Python venv and declared `requirements.txt` | Install without relying on existing environment | **PASS** after escalated network permission; initial sandbox attempt failed to reach PyPI | Medium. Version ranges are not a lockfile; repeatability across future releases is not guaranteed. |
| UI02 | README command in fresh venv, server port 8521, HTTP request | Server starts and returns HTTP 200 | **PASS**, actual HTTP 200; AppTest executed dashboard in same environment | Medium. HTTP response alone does not prove every browser interaction. |
| UI03 | Enable hypothetical case, change margin, reset baseline; enter zero price | Controls rerun, reset, and error without unsupported result | **PASS**, `test_dashboard_hypothetical_scenario_invalid_input_and_reset` | High. Does not cover every widget combination or browser. |
| UI04 | Identical equal-weight backtest run twice | Identical return series | **PASS**, `test_p02_estimates_benchmark_and_reproducibility` | Medium. Historical data and model versions must also be retained; no dependency lockfile. |
| UI05 | Live Purdue endpoint, credentials and actual model response | Authenticate, return and validate genuine completion | **NOT RUN**: no authorized credentials/model response available for this validation | High. Test with authorized access and retain dated provider response and human review before relying on AI. |

### Interpretation and unresolved controls

The conflict fixture is deliberately hypothetical. It tests corporate and mandate outputs together and confirms the tested decision function does not let an attractive value override the injected turnover failure. It does not mean the app is ready to allocate: as-of dates and source identity are not enforced end-to-end for shared input; standalone helper accepts an unsourced market price; source IDs in AI text are not proof of evidentiary support; and semantic contradictions can pass lexical checks. Prices have no vendor vintage timestamps, so absence of look-ahead cannot be fully verified. Liquidity and fund exemptions, actual five-year CPI objective, calendar-year loss definition and breach response, optimizer target, benchmark proxy, live holdings, valuation bridge and source-backed valuation remain unresolved. AI outputs require human review, and human acceptance must not substitute for fixing binding mandate failures.

The equity bridge assumes dollar millions and million shares and computes dollars per share; unit consistency is demonstrated arithmetically, not enforced by a type system. Annualized portfolio estimates are sample statistics, while the WMT–IVV link is an instantaneous hypothetical sensitivity, not an annualized return. Exact cost sizing and benchmark comparability are not established by the tests. No API success, final human committee recommendation, or strategy performance claim is represented here. Locked predictions and experiments were not modified by this validation.

**Working-record timestamp:** 2026-10-20T00:53:34.788854+00:00 (latest recorded validation run)  
**Frozen Brightspace PDF status:** **Not available in this repository.** This working Markdown file cannot be represented as content-equivalent to the frozen submission until the submitted PDF is supplied and compared. Do not backdate or edit either record to create a match.

## Validation record

The latest executable validation run used `python scripts/run_validation.py` and recorded:

- Result: **35 passed, 1 skipped**.
- Test framework: pytest 8.4.2 on Python 3.14.7.
- Machine-readable evidence: [`outputs/validation_execution_results.json`](../outputs/validation_execution_results.json) and [`outputs/pytest_junit.xml`](../outputs/pytest_junit.xml).
- Historical reconciliation, opening balance-sheet reconciliation, five-year statement articulation, cash-flow-to-cash reconciliation, PP&E/debt/equity roll-forwards, DCF boundary/monotonicity, bridge, peer-policy, scenario, and high-risk failure tests passed.
- The known-answer DCF test was **skipped**, not passed, because an independently published expected-answer set was not supplied.

### Locked changed-input evidence

`WMT_locked_changed_input_record.md` remains immutable historical evidence. Its precommitted prediction was that reducing capex from 3.8% to 3.5% would leave EBIT unchanged and increase FCFF. Execution matched that direction: FY2031 EBIT was unchanged and FCFF increased from $14,868.6m to $16,582.6m in the legacy training case. This is a directional-model check, not a Walmart valuation conclusion.

## Named AI-tool disclosure

**Tool:** OpenAI Codex / GPT-based coding and drafting assistant.  
**Uses in this repository:** repository scaffolding; Python/Streamlit implementation; test creation and execution; data-structure and source-registry support; documentation and memo drafting; and interface workbench implementation.

**Human responsibilities retained:** selecting or rejecting assumptions; source verification; normalization decisions; recommendation ownership; valuation-date data; committee action; partner challenges; and final submission review.

### AI-use log

| ID | Original AI suggestion | Why it mattered | Independent evidence checked | Human decision |
|---|---|---|---|---|
| AI-001 | Use separate segment revenue drivers, gross margins, working-capital assumptions, and FCFF mechanics. | Determines forecast and valuation architecture. | FY2026 Walmart 10-K consolidated statements and Note 11 segment disclosures recorded in the evidence registry. | **Awaiting human decision** — accept, correct, qualify, or reject. |

## Submission-controlled files still required

1. Compare this Markdown file against the frozen `Validation-and-AI-Use.pdf` submitted to Brightspace and correct only through a documented new submission workflow.
2. Replace the three transcript placeholders with the corrected, submitted transcripts verbatim.
3. Confirm the instructional team has access to the chosen repository URL and commit history.

## Appendix: actual AI challenge response

## Original response as supplied

```json
{
  "investment_action_proposal": [
    "Defer any potential allocation decisions until corporate valuation and portfolio liquidity are verified."
  ],
  "supporting_evidence": [
    "WMT_HISTORY",
    "MERIDIAN_PRICES",
    "MERIDIAN_MANDATE"
  ],
  "contradictory_evidence": [
    "Historical revenue trends conflict with the lack of a current valuation anchor.",
    "Portfolio backtest results fail to satisfy the full horizon required by the mandate."
  ],
  "challenged_assumptions": [
    "The assumption of fund eligibility for concentration exemptions is unverified.",
    "The adequacy of current liquidity measures for meeting redemption requirements is unproven.",
    "The validity of the short-term backtest as a proxy for long-term objective achievement is questionable."
  ],
  "material_unresolved_questions": [
    "What is the current market valuation and specific weighting of the target security within the broad index?",
    "Do the selected exchange-traded funds meet the specific liquidity and exemption criteria defined in the mandate?",
    "How is the calendar-year loss limit measured and what is the formal breach response protocol?"
  ],
  "conditions_required": [
    "Obtain human analyst approval for all operating forecasts and scenario inputs.",
    "Confirm the actual liquidity profiles and issuer classifications for all portfolio components.",
    "Establish a definitive valuation bridge and cost of capital."
  ],
  "reversal_triggers": [
    "A breach of the undefined calendar-year loss threshold.",
    "Failure to meet the specific redemption timelines mandated for the reserve.",
    "Significant deviation in realized margins compared to the base scenario."
  ],
  "system_reliability_concerns": [
    "Missing timestamps for vendor data prevent certainty regarding temporal relevance.",
    "The absence of a point-in-time inflation series renders objective verification impossible."
  ],
  "proposed_system_decision": "DEFER",
  "mandate_status": "REVIEW",
  "evidence_status": "INCOMPLETE"
}
```


