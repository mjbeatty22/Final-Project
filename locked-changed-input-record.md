# Locked Changed-Input Record

## Before the experiment — human-authored prediction

- Experiment title: What happens when the hypothetical risk-free rate changes from 4.0% to 5.1%?
- Date and time: 12:33 AM on 12/10/2026
- Baseline input: 4.0% risk-free rate
- Changed input: 5.1% risk-free rate
- Units: 1.1 percentage points, or 110 basis points
- Human-authored AI-off prediction: I think the WACC increasing will decrease the share price.
- Expected corporate valuation direction: decrease
- Expected investment input direction: decrease
- Expected portfolio allocation direction: decrease
- Expected return direction: decrease
- Expected risk direction: increase
- Expected mandate compliance: no change
- Expected committee decision effect: no change
- Financial reasoning: I expect these reasonings because in another class, when evaluating Costco's share price and adjusting the WACC, the share price would decrease when the WACC would increase. This is the reasoning for my predictions.

## Commit evidence

- Git commit identifier: 2f20e47a776387cabfac79b3eb31469f1fe063ff

## After the experiment

- Actual results:
- Prediction versus actual comparison:
- Failure diagnosis:
- Final analyst interpretation:

### Executed experiment — 2026-12-10

Original prediction commit: [`2f20e47a776387cabfac79b3eb31469f1fe063ff`](https://github.com/mjbeatty22/Final-Project/commit/2f20e47a776387cabfac79b3eb31469f1fe063ff). The prediction above is unchanged. GitHub's committed file is at the repository root; this local record is under `docs/`. The execution timestamp, full precision values, source-data hashes, weights, rule verdicts and configuration are in `outputs/capstone_locked_experiment_2026-12-10.json`. All Walmart valuation inputs and the IVV holding weight below are hypothetical, not current sourced market facts. The portfolio is the historical equal-weight case. No AI interpretation was available or accepted.

The only changed input was the illustrative risk-free rate (4.0% to 5.1%). This increased calculated WACC from 8.5254% to 9.5254%, exactly 100 basis points. The hypothetical WMT price was $100, terminal growth 2.5%, WMT weight within IVV 2%, and portfolio IVV weight 25%. Other inputs and model configuration were held constant.

| Output | Baseline | Changed | Difference (changed − baseline) | Predicted direction | Actual direction | Prediction supported? |
| --- | ---: | ---: | ---: | --- | --- | --- |
| Base intrinsic value ($/share) | $22.7538 | $18.5463 | −$4.2075 | Decrease | Decrease | Yes, for intrinsic value; market price was fixed. |
| Bear intrinsic value ($/share) | $12.1862 | $9.4813 | −$2.7049 | Decrease (corporate valuation) | Decrease | Yes. |
| Base value/price gap, not annual return | −77.2462% | −81.4537% | −4.2075 percentage points | Not separately stated | More negative | Not assessed. |
| Valuation-implied annual return | Not calculated | Not calculated | Not available | Not separately stated | Not available | Not assessable; the price gap is not an annual return. |
| Shared WMT shock (Bear value/price − 1) | −87.8138% | −90.5187% | −2.7049 percentage points | Decrease | More negative | Yes. |
| WMT contribution to IVV | −1.7563% | −1.8104% | −0.0541 percentage points | Decrease (investment input) | More negative | Consistent with the predicted decrease. |
| WMT contribution to portfolio | −0.4391% | −0.4526% | −0.0135 percentage points (−1.3525 bp) | Decrease (investment input) | More negative | Consistent with the predicted decrease. |
| Each target fund weight (SGOV, IEI, SPIB, IVV) | 25.00% | 25.00% | 0.00 percentage points | Decrease, fund unspecified | No change | No. |
| Portfolio expected annual return (historical estimate) | 6.4088% | 6.4088% | 0.0000 percentage points | Decrease | No change | No. |
| Portfolio annualized estimated risk | 5.8545% | 5.8545% | 0.0000 percentage points | Increase | No change | No. |
| Subsequent annual rebalance turnover | 2.6629% | 2.6629% | 0.0000 percentage points | Not stated | No change | Not assessed. |
| Total modeled transaction cost | 0.256657% | 0.256657% | 0.000000 percentage points | Not stated | No change | Not assessed. |
| Mandate compliance | 2 PASS / 6 REVIEW / 0 FAIL | 2 PASS / 6 REVIEW / 0 FAIL | No change | No change | No change | Yes; REVIEW is not a compliance pass. |
| Investment action | Defer allocation | Defer allocation | No change | No change (committee decision) | No change | Yes. |
| System decision | DEFER | DEFER | No change | No change (committee decision) | No change | Yes. |

**Failure diagnosis.** The valuation and stress moved as expected because a higher discount rate lowered the DCF value and the resulting price shock is multiplied by the fixed assumed fund and portfolio exposures. The allocation, expected return and annualized volatility predictions were not supported. Technically, this experiment selected the existing equal-weight rule, which fixes each target weight; its expected return and risk come from historical ETF returns and covariance. The app does not pass the WMT shock into those estimates or automatically rebalance in response. Financially, a change to an individual company's estimated value is not by itself a justified change to a diversified fund's expected return or volatility. The isolated shock is a sensitivity, not the overall portfolio's annualized risk.

The modeled initial funding turnover is 100% and its cost is 25 basis points; the subsequent turnover and cost are calculated separately. Total transaction costs sum those modeled charges and are unchanged. The 25% annual cap is screened on subsequent rebalance turnover, not the initial funding trade. The stress-review threshold remains at −0.5% of portfolio value; neither modeled contribution crosses it. Mandate verdicts and the incomplete AI/evidence gate remain unchanged, so the system and investment action remain deferred. These are calculated consequences of hypothetical inputs, not investment advice.

**Final analyst interpretation:** Pending Mark's review and independent interpretation. This result shows the implemented transmission for the selected inputs; it does not establish a real Walmart valuation, a forecast return, a complete portfolio stress, or mandate compliance.
