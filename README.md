I used OpenAI Codex (GPT-6 as identified in the development environment) for coding, financial-methodology discussion, validation and documentation, and Purdue GenAI Studio `gemma4:26b-a4b` for a manual qualitative committee review. Earlier Project 2 Codex model versions were not exposed.

The analysis and final decision are mine, subject to my review and approval. This project is educational and is not investment advice.

# FIN 439: Walmart and Meridian Investment Committee Dashboard

## Purpose and decision

This local Streamlit application connects an existing Walmart corporate valuation with the Meridian Foundation portfolio-management project. It asks how a company-level downside scenario might affect a diversified portfolio while respecting its mandate. It is a research and teaching tool, **not ready for live investment decisions**.

The current **proposed investment action is to defer allocation**; the **system decision is DEFER**. A sourced current Walmart valuation and dated Walmart weight in IVV are missing, and several mandate terms and liquidity checks remain unresolved. Mark has not approved a final allocation. The mandate's investment universe is not silently expanded to include a direct Walmart position.

## Architecture and reuse

```text
Walmart history + forecast assumptions        Meridian fund prices + original mandate
                 |                                      |
     Existing Project 1 model                    Existing Project 2 model
     forecasts → FCFF → WACC → DCF               weights → risk/costs → screens
                 |                                      |
          Bear value / assumed price                    |
                 └── WMT shock × WMT share of IVV × portfolio IVV weight
                                         |
                         isolated one-period portfolio stress
                                         |
                    deterministic constraints + human-reviewed AI
                                         |
                          committee decision and evidence
```

Project 1's `src/three_statement.py`, `src/wmt_dcf.py`, historical data, scenarios and tests are reused. Project 2's `meridian_portfolio/src/backtest.py`, mandate, fund prices and tests are reused. `integration.py` connects them; `ai_committee.py` provides qualitative interpretation with validation and human review. The portfolio engine is loaded separately to avoid the two projects' `src` package-name collision. Earlier standalone apps remain available as `app.py` and `meridian_portfolio/app.py`. See [reuse inventory](docs/reuse-inventory.md).

The shared input is the **Bear DCF price shock**, transmitted using a hypothetical WMT weight in IVV. The result is not an annualized return, a total portfolio loss or evidence that WMT and IVV have the same expected return. It does not automatically alter portfolio weights, expected return or volatility. The current dashboard keeps this example clearly hypothetical.

## Requirements and setup

Python **3.14.7 on Windows** was used in the clean-environment validation; other Python versions and macOS have not been independently tested. Install Python, Git and access to this repository first. From a terminal:

```text
git clone https://github.com/mjbeatty22/Final-Project.git
cd Final-Project
```

**Repository publication blocker:** the prediction commit at the link above was verified, but this working directory has no accessible Git checkout and the integrated application, documentation and result files have not been verified as pushed to that repository. The clone instructions will work for the full application only after those files are committed and pushed. Verify the repository contents before sharing this README.

Create and activate an isolated environment, then install dependencies from the project root:

**Windows PowerShell**

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**macOS** (requires an installed `python3.14`; commands are provided but not tested on macOS)

```bash
python3.14 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

To launch the integrated dashboard on either system:

```bash
python -m streamlit run integrated_app.py
```

Open the local URL printed by Streamlit, normally `http://localhost:8501`. Use `Ctrl+C` in the terminal to stop it. If PowerShell blocks activation, consult your local execution policy or call `.venv\Scripts\python.exe` directly. If a dependency is missing, confirm the environment is activated and reinstall `requirements.txt`.

## Optional Purdue GenAI Studio configuration

The dashboard runs without an API key; AI review remains incomplete until an actual response is obtained and reviewed. To use Purdue's API, obtain an API key through your own GenAI Studio account as described in the [official API documentation](https://docs.rcac.purdue.edu/services/genai/api/). Store it in the shell environment **before launching Streamlit**:

```powershell
$env:GENAI_API_KEY = 'your-key'
python -m streamlit run integrated_app.py
```

On macOS:

```bash
export GENAI_API_KEY='your-key'
python -m streamlit run integrated_app.py
```

`.env.example` lists the variable but the app **does not load a `.env` file automatically**. Never commit a real key. In **AI Committee Analyst**, load the models available to your key, select one, inspect the exact prompt and request analysis. The app calls Purdue's documented model-list and chat-completions endpoints; a live application API call has not been verified for this project.

For the manual fallback, download the exact prompt shown in the AI section, submit it through an authorized AI interface, and paste the complete unedited response back into the dashboard with the model/provider and date. Validate it, enter a human disposition and notes, then download the complete review record. Records are session-only until downloaded. AI output cannot override the mandate. See [AI protocol](docs/ai-committee-protocol.md) for preservation, privacy and limitations.

## Using the dashboard

1. **Executive Committee Dashboard:** review the proposed action, system decision, conditions, data date and mandate status. REVIEW means unresolved, not compliant.
2. **Corporate Finance Analysis:** inspect reported history and pending forecast assumptions. Enable the sidebar's hypothetical example for the DCF, upside/downside cases, bridge and sensitivity; none is a sourced current valuation.
3. **Investment Management:** select a portfolio rule and cost assumption in the sidebar; inspect weights, historical estimates, turnover, costs and rule-by-rule screens. The benchmark shown is a proxy, not the actual global mandate benchmark.
4. **Integrated Scenario Analysis:** compare the fixed baseline with changed sidebar settings and trace the WMT shock into IVV. **Reset to baseline** restores the controls. A scenario is not an approved allocation.
5. **AI Committee Analyst:** inspect the evidence packet, use Purdue or the manual fallback, validate the response and record human review. Changing inputs invalidates the prior review's evidence snapshot.
6. **Validation and System Reliability:** inspect test documentation, sources, locked prediction and limitations. Recorded test results are dated; they are not a live health check.

## Tests and recorded output

From the activated project root:

```bash
python -m pytest -q -p no:cacheprovider
cd meridian_portfolio
python -m pytest -q -p no:cacheprovider
```

The most recent documented clean-environment run on 2026-12-10 reported **58 passed, 1 skipped** in the root suite and **11 passed** in Meridian. The skip is a DCF test without an independently published expected-answer set. The [test register](docs/validation-and-ai-use.md) records tests, two failed controls, limitations and corrective actions. Passing tests does not establish investment suitability.

The [baseline output](outputs/capstone_baseline_2026-12-10.json) and [changed-input output](outputs/capstone_changed_2026-12-10.json) are labeled extracts from the actual [combined executed record](outputs/capstone_locked_experiment_2026-12-10.json), not new runs. They use hypothetical valuation inputs. The [locked record](docs/locked-changed-input-record.md) preserves Mark's prediction and compares the observed results. Do not overwrite the original record or rerun the locked experiment as if it were the original.

## Data and limitations

- Walmart FY2026 [Form 10-K](https://www.sec.gov/Archives/edgar/data/104169/000010416926000055/wmt-20260131.htm), fiscal year ended 2026-01-31, filed 2026-03-13, and [FY2025 Form 10-K](https://www.sec.gov/Archives/edgar/data/104169/000010416925000021/wmt-20250131.htm), filed 2025-03-14. Statements are USD millions except per-share items; see [evidence registry](data/evidence_registry.json).
- Yahoo Finance monthly adjusted closes for SGOV, IEI, SPIB and IVV, October 2021–September 2026, downloaded 2026-10-22; see [fund sources](meridian_portfolio/data/fund_sources.md). The out-of-sample period is 23 months; vendor publication/vintage timestamps are unavailable.
- [Meridian mandate](meridian_portfolio/data/mandate_source.md) is a local transcription. The calendar-loss measure and response, optimization target, liquidity and fund exemptions need further verification. The 6.5% teaching threshold does not replace CPI + 4% net over rolling five years.
- The price-source helper can accept an unsourced price, and the AI prose guard can miss a contradiction. Shared-input units and dates are not enforced end-to-end. The current integration is hypothetical and cannot establish a current valuation, actual IVV exposure, a complete stress, mandate compliance or future performance.

## Repository guide and documentation

```text
integrated_app.py              Dashboard and committee workflow
integration.py                 Corporate-to-portfolio adapter and deterministic decision
ai_committee.py                Purdue request, schema and AI review guards
src/ and data/                 Existing Walmart model, data and assumptions
meridian_portfolio/            Existing portfolio model, mandate, prices and tests
tests/                         Corporate, integration, AI and UI tests
docs/                          Plans, methodology, records and committee documents
outputs/                       Executed artifacts; most generated files are ignored by Git
legacy/                        Preserved original source materials
```

- [Decision memo](docs/decision-memo.md) · [Integration methodology](docs/integrated-methodology.md) · [Integration plan](docs/integration-plan.md) · [Reuse inventory](docs/reuse-inventory.md)
- [Validation and AI use](docs/validation-and-ai-use.md) · [Executed validation summary](docs/integration-validation.md) · [Installation and launch validation](docs/launch-validation.md) · [AI challenge record](docs/ai-challenge-record.md) · [AI protocol](docs/ai-committee-protocol.md)
- [Locked changed-input record](docs/locked-changed-input-record.md) · [Launch post draft](docs/launch-post.md) · [Project 2 submission manifest](meridian_portfolio/docs/submission-manifest.md)

Edition A/B and previous prediction records are preserved. The draft memo, launch post, human ownership statements, final analyst interpretation and final decision require Mark's review. Confirm course submission requirements and repository contents before sharing.
