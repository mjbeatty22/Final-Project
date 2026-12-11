# FIN 439 Investment Committee Decision Memo

**AI use:** OpenAI Codex (GPT-6, as identified in the development environment) assisted with coding, testing, financial methodology and drafting. Purdue GenAI Studio `gemma4:26b-a4b` generated a qualitative committee review that I accepted; the model's additional version was not exposed. The Purdue response was obtained through a manual interaction, not a verified application API call. **Mark: confirm this disclosure before submission.**

**Ownership and purpose:** The analysis and final decision are mine, subject to my review and approval. This project is educational and is not investment advice. **Mark: review and approve this ownership statement and the recommendation before submission.**

## 1. Executive Recommendation

**Proposed investment action: defer any allocation. System decision: DEFER.** Do not deploy live capital until the valuation and fund exposure are sourced, liquidity and mandate questions are resolved, and I approve the final decision. The system is not yet reliable enough for committee decision use. **Recommendation and any allocation require Mark's personal approval.**

## 2. Corporate Finance Evidence

No current, sourced Walmart intrinsic value is available: the Edition B valuation date, market price, WACC inputs, current shares and enterprise-to-equity bridge remain unresolved. Walmart's fiscal 2026 statements are sourced to its [Form 10-K](https://www.sec.gov/Archives/edgar/data/104169/000010416926000055/wmt-20260131.htm), for the year ended January 31, 2026. The FY2027–FY2031 Base/Bull/Bear forecasts are screen-grade analyst assumptions, not management guidance; the Base case assumes 3.7% of revenue in capital expenditure and a 24.42% operating tax rate. Forecast approval remains pending. [Sources and assumptions](../data/three_statement_inputs.json)

In the **hypothetical** locked experiment, baseline WACC of 8.53%, terminal growth of 2.5%, and an assumed $100 share price produced Base intrinsic value of $22.75/share and Bear value of $12.19/share. These are illustrations, not a current valuation. Increasing WACC by one percentage point reduced those values to $18.55 and $9.48, demonstrating material sensitivity to discount-rate assumptions. A price-to-value gap is not an annualized expected return. [Locked record](locked-changed-input-record.md)

## 3. Investment Evidence

The executed historical example uses 25% each in SGOV, IEI, SPIB and IVV. Its estimated annual return is 6.41% and estimated annual volatility is 5.85%; these are historical estimates, not forecasts. At an assumed 25-basis-point one-way cost, initial funding cost 25 basis points and the later modeled rebalance turnover was 2.66%; total modeled costs were approximately 25.67 basis points over the test, including initial funding. [Executed output](../outputs/capstone_locked_experiment_2026-12-10.json)

The screen returned **2 PASS, 6 REVIEW, 0 FAIL**. REVIEW is not compliance: reserve-asset eligibility, fund liquidity and exemptions require evidence, and the loss measure and response remain undefined. The mandate seeks CPI + 4% net over rolling five years and uses a 60% global-equity / 40% U.S. investment-grade-bond benchmark. The app's 60% IVV / 40% SPIB comparison is a U.S.-equity / corporate-bond proxy, not the mandate benchmark. Monthly adjusted prices run through September 2026 and were downloaded October 22, 2026. [Mandate](../meridian_portfolio/data/mandate_source.md); [price source](../meridian_portfolio/data/fund_sources.md)

## 4. Integrated Decision

The Bear DCF value is divided by the assumed WMT price to produce a hypothetical price shock. The portfolio component multiplies that shock by WMT's assumed weight within IVV and the portfolio's IVV weight. In the locked example, the **assumed**, unsourced WMT weight was 2%; the portfolio's IVV weight was 25%. The resulting isolated contribution was −0.439% of portfolio value at baseline and −0.453% after the WACC increase. This single-period sensitivity can inform review, but it neither forecasts IVV returns nor automatically changes portfolio weights, expected return or volatility.

There is no verified attractive-current-valuation versus mandate conflict to resolve: the valuation and holding weight are unavailable. In a separate synthetic validation, an attractive valuation combined with a 30% turnover breach produced a mandate FAIL and REVISE; valuation did not override the constraint. [Validation register](validation-and-ai-use.md)

## 5. System Reliability

The clean-environment root suite returned **58 passed, 1 skipped**; the Meridian suite returned **11 passed**. The app started and returned HTTP 200. Passing software tests does not establish financial validity or investment suitability. Validation also found that a date-matched but unsourced market price can pass a helper check, and that an AI prose validator accepted a contradictory paraphrase. Actual Purdue API operation was not verified. [Validation register](validation-and-ai-use.md)

The locked experiment supported my predicted decrease in intrinsic value and the shared stress input, but did not support my predicted changes in portfolio weights, expected return or annualized risk. The equal-weight rule and historical return estimates do not consume the WMT shock. My original prediction was preserved; my final interpretation remains to be completed. [Locked record](locked-changed-input-record.md)

The Purdue AI review recommended DEFER. I accepted its response; the challenge record notes that a short backtest cannot establish compliance and that missing valuation evidence is not itself a contradiction with revenue history. Agreement between AI tools is not independent verification. [AI challenge](ai-challenge-record.md)

## 6. Conditions and Reversal Triggers

Before any allocation, obtain a dated, sourced WMT price, valuation bridge, shares, WACC assumptions and IVV constituent weight; validate fund liquidity and exemptions; define the calendar-loss measure and breach response; agree an optimization target; and secure my approval. Use the actual mandate, including the 25% annual turnover cap absent approval and the 3% payout reserve requirement, rather than replacing it with teaching proxies.

Escalate or stop if a binding rule fails, projected annual turnover exceeds 25% without approval, reserve coverage falls below 3% under confirmed eligibility, required evidence becomes stale, or material operating results undermine the forecast. The app's −0.5% isolated-stress review threshold is **hypothetical**, not a mandate loss limit. Define and approve a measurable calendar-loss trigger before using it operationally.

Before approving the **system** for decision use, repair and retest source/date and AI-contradiction controls; verify a genuine Purdue API interaction; validate portfolio trading costs, liquidity, benchmark and point-in-time data; and complete independent financial review. **All implementation conditions and triggers require Mark's approval.**

## 7. Limitations

The 23-month out-of-sample period is shorter than the mandate horizon and five-year objective; monthly prices lack historical publication timestamps. The model cannot establish a current WMT valuation, actual IVV WMT exposure, full portfolio stress, mandate compliance or future returns. DCF terminal assumptions, historical estimates, the 6.5% teaching threshold and a simplified cost model introduce uncertainty. AI may invent or misinterpret evidence, and a schema pass does not prove its claims. Final investment judgment and submission approval remain mine.
