# Lab 19 — Legend Panel

Student: Elijah Riley

## Question

When three investors’ skills read the same 10-K facts, where do they agree, where do they split — and would you trust the panel?

## Known-answer run: COST

| Investor | Check | Result |
|---|---|---|
| Buffett | ROE of 15% or more every year | pass |
| Buffett | Owner earnings positive every year | pass |
| Buffett | Owner earnings grew, first year to last | pass |
| Cathie Wood | Revenue grew 15% or more a year, first year to last | fail |
| Cathie Wood | R&D 5% or more of revenue, latest year | not known |
| Burry | Operating cash flow at least net income every year | pass |
| Burry | Liabilities no more than twice equity, latest year | pass |

- Buffett: 3 pass; 0 fail; 0 not known — screen passes.
- Cathie Wood: 0 pass; 1 fail; 1 not known — screen fails.
- Burry: 2 pass; 0 fail; 0 not known — screen passes.

Facts and all three memos are included below and in `data.json`; the app displays the memos side by side.

Revenue CAGR is 7.51%. R&D is not found in all selected years and its check stays not known. Liabilities/equity matches 2.11, 1.75, 1.96, 1.64 and 1.49. Lowering the growth threshold to 5% changes only Wood’s growth check to pass.

## Project 2 company: Apple (AAPL)

Fund: SPY. Apple was its largest holding at 7.69% as of November 4, 2026, verified against [State Street’s official holdings](https://www.ssga.com/us/en/individual/etfs/state-street-spdr-sp-500-etf-trust-spy). Apple files a 10-K, so no fallback company was needed. SEC facts were downloaded November 5, 2026.

| Investor | Check | Result |
|---|---|---|
| Buffett | ROE of 15% or more every year | pass |
| Buffett | Owner earnings positive every year | pass |
| Buffett | Owner earnings grew, first year to last | pass |
| Cathie Wood | Revenue grew 15% or more a year, first year to last | fail |
| Cathie Wood | R&D 5% or more of revenue, latest year | pass |
| Burry | Operating cash flow at least net income every year | fail |
| Burry | Liabilities no more than twice equity, latest year | fail |

- Buffett: 3 pass; 0 fail; 0 not known — screen passes.
- Cathie Wood: 1 pass; 1 fail; 0 not known — screen fails.
- Burry: 0 pass; 2 fail; 0 not known — screen fails.

Facts and all three memos are included below and in `data.json`; the app displays the memos side by side.

Revenue CAGR is 4.97%, so Apple fails growth at both the original 15% and probed 5%. Latest R&D/revenue is 9.56%, which passes. Burry’s cash check fails because fiscal 2025 operating cash flow of 111,482 is below net income of 112,010 USD millions. Latest liabilities/equity is 2.61, which also fails. No missing inputs were filled with guesses.

## My retained threshold

I kept 15% because this lens is supposed to identify unusually fast growth, even if strong mature companies fail.

## My screening decision

Only with a condition: I would use the panel to flag companies for research, then verify the filings and investigate failed or unknown checks.

## Partner work

I reported completing the partner decisions in person.

### Bull case

Apple passes all three Buffett checks, showing consistent profitability and positive owner earnings. Owner earnings increased from the first year to the last, supporting its ability to generate cash.

### Bear case

Apple’s operating cash flow fell below net income in fiscal 2025, failing Burry’s every-year requirement. Strong Buffett results do not erase that failure or the leverage concern.

### Reflection

The panel showed different strengths and weaknesses rather than a single answer. Lowering the growth threshold helped COST pass that check, but Apple still failed at 4.97%, showing that the effect depends on the company.

## Verification and AI use

AI helped implement the code and write the labeled investor simulations. I selected the threshold and wrote the explanations/partner sections. The panel uses shared facts and explicit checks, not independent evidence from three sources. All six memos pass the printed-number audit; an injected unprinted number is flagged in each. The audit checks tokens, not the truth of a claim. See verify_submission.py for the repeatable saved-run checks.

I will upload the files and submit the actual GitHub links myself.

## Run and verify

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m streamlit run app.py
.venv/bin/python verify_submission.py
```

The saved runs are bundled in data.json. The app expands them into outputs/ on first launch; saved edits remain there. No download is needed to view COST or AAPL. Code uses SEC annual 10-K facts, explicit tag priority and latest filings. Missing values stay missing. Owner earnings subtract total capital spending; the proxy is not a maintenance-capex estimate. Checks use unrounded values. New downloads use your real name and email in the SEC header.

## COST — investor memos

### Buffett

Buffett-style educational simulation — verdict: own the business as a business-quality judgment, conditional on further moat and management research.

All selected years pass the ROE and positive owner-earnings checks, and owner earnings grew from 3,501 to 9,382 USD millions. Latest ROE is 25.8%. Consistent profitability and cash left after total capital spending support earning power. This owner-earnings proxy subtracts total capital spending rather than estimated maintenance spending. The facts do not prove a durable moat or trustworthy management, and the panel supplies no price-based judgment.


### Cathie Wood

Cathie Wood-style educational simulation — verdict: screen fails, with an unresolved research-intensity check.

Revenue growth a year is 7.51%, below the 15% baseline. R&D is not found, so the research-intensity check is not known; absence of the permitted fact does not establish absence of innovation spending. These facts do not establish a strong innovation-screen fit. Historical growth and a missing expense tag cannot determine future disruption or adoption.


### Burry

Burry-style educational simulation — verdict: cash-quality and leverage screen passes.

Operating cash flow is at least net income in every selected year. Latest operating cash flow is 15,817 versus net income of 9,226, in USD millions. Latest liabilities divided by equity is 1.49, passing the leverage check. Cash backing supports the reported earnings, but this narrow screen cannot establish clean accounting or exclude hidden obligations; those require filing-footnote review.


## COST — exact printed evidence

```text
# COST — COSTCO WHOLESALE CORP /NEW
USD millions; ROE percent. Data: SEC EDGAR.
Computed/retrieved: 2026-11-05T21:34:37.131550+00:00
Recomputed from saved SEC response; computation timestamp is not a fresh download.

Fiscal year end: 2022-08-28
revenue: 226,954 | RevenueFromContractWithCustomerExcludingAssessedTax | filed 2024-10-09 | 0000909832-24-000049
net_income: 5,844 | NetIncomeLoss | filed 2024-10-09 | 0000909832-24-000049
operating_cash_flow: 7,392 | NetCashProvidedByUsedInOperatingActivities | filed 2024-10-09 | 0000909832-24-000049
capital_spending: 3,891 | PaymentsToAcquirePropertyPlantAndEquipment | filed 2024-10-09 | 0000909832-24-000049
equity: 20,642 | StockholdersEquity | filed 2023-10-11 | 0000909832-23-000042
liabilities: 43,519 | Liabilities | filed 2023-10-11 | 0000909832-23-000042
research_and_development: not found | not found
roe: 28.3% | NetIncomeLoss / StockholdersEquity × 100 (derived)
owner_earnings: 3,501 | NetCashProvidedByUsedInOperatingActivities - PaymentsToAcquirePropertyPlantAndEquipment (derived)

Fiscal year end: 2023-09-03
revenue: 242,290 | RevenueFromContractWithCustomerExcludingAssessedTax | filed 2025-10-08 | 0000909832-25-000101
net_income: 6,292 | NetIncomeLoss | filed 2025-10-08 | 0000909832-25-000101
operating_cash_flow: 11,068 | NetCashProvidedByUsedInOperatingActivities | filed 2025-10-08 | 0000909832-25-000101
capital_spending: 4,323 | PaymentsToAcquirePropertyPlantAndEquipment | filed 2025-10-08 | 0000909832-25-000101
equity: 25,058 | StockholdersEquity | filed 2026-10-07 | 0000909832-26-000093
liabilities: 43,936 | Liabilities | filed 2024-10-09 | 0000909832-24-000049
research_and_development: not found | not found
roe: 25.1% | NetIncomeLoss / StockholdersEquity × 100 (derived)
owner_earnings: 6,745 | NetCashProvidedByUsedInOperatingActivities - PaymentsToAcquirePropertyPlantAndEquipment (derived)

Fiscal year end: 2024-09-01
revenue: 254,453 | RevenueFromContractWithCustomerExcludingAssessedTax | filed 2026-10-07 | 0000909832-26-000093
net_income: 7,367 | NetIncomeLoss | filed 2026-10-07 | 0000909832-26-000093
operating_cash_flow: 11,339 | NetCashProvidedByUsedInOperatingActivities | filed 2026-10-07 | 0000909832-26-000093
capital_spending: 4,710 | PaymentsToAcquirePropertyPlantAndEquipment | filed 2026-10-07 | 0000909832-26-000093
equity: 23,622 | StockholdersEquity | filed 2026-10-07 | 0000909832-26-000093
liabilities: 46,209 | Liabilities | filed 2025-10-08 | 0000909832-25-000101
research_and_development: not found | not found
roe: 31.2% | NetIncomeLoss / StockholdersEquity × 100 (derived)
owner_earnings: 6,629 | NetCashProvidedByUsedInOperatingActivities - PaymentsToAcquirePropertyPlantAndEquipment (derived)

Fiscal year end: 2025-08-31
revenue: 275,235 | RevenueFromContractWithCustomerExcludingAssessedTax | filed 2026-10-07 | 0000909832-26-000093
net_income: 8,099 | NetIncomeLoss | filed 2026-10-07 | 0000909832-26-000093
operating_cash_flow: 13,335 | NetCashProvidedByUsedInOperatingActivities | filed 2026-10-07 | 0000909832-26-000093
capital_spending: 5,498 | PaymentsToAcquirePropertyPlantAndEquipment | filed 2026-10-07 | 0000909832-26-000093
equity: 29,164 | StockholdersEquity | filed 2026-10-07 | 0000909832-26-000093
liabilities: 47,935 | Liabilities | filed 2026-10-07 | 0000909832-26-000093
research_and_development: not found | not found
roe: 27.8% | NetIncomeLoss / StockholdersEquity × 100 (derived)
owner_earnings: 7,837 | NetCashProvidedByUsedInOperatingActivities - PaymentsToAcquirePropertyPlantAndEquipment (derived)

Fiscal year end: 2026-08-30
revenue: 303,154 | RevenueFromContractWithCustomerExcludingAssessedTax | filed 2026-10-07 | 0000909832-26-000093
net_income: 9,226 | NetIncomeLoss | filed 2026-10-07 | 0000909832-26-000093
operating_cash_flow: 15,817 | NetCashProvidedByUsedInOperatingActivities | filed 2026-10-07 | 0000909832-26-000093
capital_spending: 6,435 | PaymentsToAcquirePropertyPlantAndEquipment | filed 2026-10-07 | 0000909832-26-000093
equity: 35,803 | StockholdersEquity | filed 2026-10-07 | 0000909832-26-000093
liabilities: 53,242 | Liabilities | filed 2026-10-07 | 0000909832-26-000093
research_and_development: not found | not found
roe: 25.8% | NetIncomeLoss / StockholdersEquity × 100 (derived)
owner_earnings: 9,382 | NetCashProvidedByUsedInOperatingActivities - PaymentsToAcquirePropertyPlantAndEquipment (derived)
ROE of 15% or more every year: pass
Owner earnings positive every year: pass
Owner earnings grew, first year to last: pass

Panel evidence
Growth threshold: 15%
Revenue growth a year: 7.51%
2022-08-28 | R&D / revenue: not known | Liabilities / equity: 2.11
2023-09-03 | R&D / revenue: not known | Liabilities / equity: 1.75
2024-09-01 | R&D / revenue: not known | Liabilities / equity: 1.96
2025-08-31 | R&D / revenue: not known | Liabilities / equity: 1.64
2026-08-30 | R&D / revenue: not known | Liabilities / equity: 1.49
Buffett: 3 pass; 0 fail; 0 not known — screen passes
ROE of 15% or more every year: pass
Owner earnings positive every year: pass
Owner earnings grew, first year to last: pass
Cathie Wood: 0 pass; 1 fail; 1 not known — screen fails
Revenue grew 15% or more a year, first year to last: fail
R&D 5% or more of revenue, latest year: not known
Burry: 2 pass; 0 fail; 0 not known — screen passes
Operating cash flow at least net income every year: pass
Liabilities no more than twice equity, latest year: pass
```

## AAPL — investor memos

### Buffett

Buffett-style educational simulation — verdict: own the business as a business-quality judgment, conditional on further moat and management research.

Every selected year passes the ROE and positive owner-earnings checks. Owner earnings grew from 111,443 to 136,056 USD millions between the first and last years, although the intervening path was uneven. Latest net income is 132,175 and capital spending is 9,041 USD millions. Cash remaining after total capital spending supports earning power, but the proxy does not isolate maintenance needs. Latest ROE of 117.9% uses book equity as its denominator and does not independently establish a durable competitive advantage. The facts cannot establish management integrity or a suitable stock price.


### Cathie Wood

Cathie Wood-style educational simulation — verdict: growth-and-reinvestment screen fails.

Revenue growth a year is 4.97%, below the 15% baseline. Latest R&D is 9.56% of revenue, so the research-intensity check passes. The evidence shows substantial reported research spending relative to revenue, but the historical growth requirement is not met. Neither expense intensity nor historical revenue establishes successful disruption or future adoption. Both required inputs are available; this split comes from the criteria rather than a missing R&D value.


### Burry

Burry-style educational simulation — verdict: cash-quality and leverage screen fails.

The every-year cash-backing check fails: in the fiscal year ending 2025-09-27, operating cash flow of 111,482 is below net income of 112,010 USD millions. Latest operating cash flow of 145,097 exceeds net income of 132,175 USD millions, but a later recovery does not erase an earlier failure of an every-year rule. Latest liabilities divided by equity is 2.61, failing the leverage check. These are reasons for closer examination, not proof of accounting misconduct or hidden liabilities; the panel has not performed a footnote investigation.


## AAPL — exact printed evidence

```text
# AAPL — Apple Inc.
USD millions; ROE percent. Data: SEC EDGAR.
Computed/retrieved: 2026-11-05T21:39:10.480858+00:00
Fresh SEC download.

Fiscal year end: 2022-09-24
revenue: 394,328 | RevenueFromContractWithCustomerExcludingAssessedTax | filed 2024-11-01 | 0000320193-24-000123
net_income: 99,803 | NetIncomeLoss | filed 2024-11-01 | 0000320193-24-000123
operating_cash_flow: 122,151 | NetCashProvidedByUsedInOperatingActivities | filed 2024-11-01 | 0000320193-24-000123
capital_spending: 10,708 | PaymentsToAcquirePropertyPlantAndEquipment | filed 2024-11-01 | 0000320193-24-000123
equity: 50,672 | StockholdersEquity | filed 2025-10-31 | 0000320193-25-000079
liabilities: 302,083 | Liabilities | filed 2023-11-03 | 0000320193-23-000106
research_and_development: 26,251 | ResearchAndDevelopmentExpense | filed 2024-11-01 | 0000320193-24-000123
roe: 197.0% | NetIncomeLoss / StockholdersEquity × 100 (derived)
owner_earnings: 111,443 | NetCashProvidedByUsedInOperatingActivities - PaymentsToAcquirePropertyPlantAndEquipment (derived)

Fiscal year end: 2023-09-30
revenue: 383,285 | RevenueFromContractWithCustomerExcludingAssessedTax | filed 2025-10-31 | 0000320193-25-000079
net_income: 96,995 | NetIncomeLoss | filed 2025-10-31 | 0000320193-25-000079
operating_cash_flow: 110,543 | NetCashProvidedByUsedInOperatingActivities | filed 2025-10-31 | 0000320193-25-000079
capital_spending: 10,959 | PaymentsToAcquirePropertyPlantAndEquipment | filed 2025-10-31 | 0000320193-25-000079
equity: 62,146 | StockholdersEquity | filed 2026-11-03 | 0000320193-26-000026
liabilities: 290,437 | Liabilities | filed 2024-11-01 | 0000320193-24-000123
research_and_development: 29,915 | ResearchAndDevelopmentExpense | filed 2025-10-31 | 0000320193-25-000079
roe: 156.1% | NetIncomeLoss / StockholdersEquity × 100 (derived)
owner_earnings: 99,584 | NetCashProvidedByUsedInOperatingActivities - PaymentsToAcquirePropertyPlantAndEquipment (derived)

Fiscal year end: 2024-09-28
revenue: 391,035 | RevenueFromContractWithCustomerExcludingAssessedTax | filed 2026-11-03 | 0000320193-26-000026
net_income: 93,736 | NetIncomeLoss | filed 2026-11-03 | 0000320193-26-000026
operating_cash_flow: 118,254 | NetCashProvidedByUsedInOperatingActivities | filed 2026-11-03 | 0000320193-26-000026
capital_spending: 9,447 | PaymentsToAcquirePropertyPlantAndEquipment | filed 2026-11-03 | 0000320193-26-000026
equity: 56,950 | StockholdersEquity | filed 2026-11-03 | 0000320193-26-000026
liabilities: 308,030 | Liabilities | filed 2025-10-31 | 0000320193-25-000079
research_and_development: 31,370 | ResearchAndDevelopmentExpense | filed 2026-11-03 | 0000320193-26-000026
roe: 164.6% | NetIncomeLoss / StockholdersEquity × 100 (derived)
owner_earnings: 108,807 | NetCashProvidedByUsedInOperatingActivities - PaymentsToAcquirePropertyPlantAndEquipment (derived)

Fiscal year end: 2025-09-27
revenue: 416,161 | RevenueFromContractWithCustomerExcludingAssessedTax | filed 2026-11-03 | 0000320193-26-000026
net_income: 112,010 | NetIncomeLoss | filed 2026-11-03 | 0000320193-26-000026
operating_cash_flow: 111,482 | NetCashProvidedByUsedInOperatingActivities | filed 2026-11-03 | 0000320193-26-000026
capital_spending: 12,715 | PaymentsToAcquirePropertyPlantAndEquipment | filed 2026-11-03 | 0000320193-26-000026
equity: 73,733 | StockholdersEquity | filed 2026-11-03 | 0000320193-26-000026
liabilities: 285,508 | Liabilities | filed 2026-11-03 | 0000320193-26-000026
research_and_development: 34,550 | ResearchAndDevelopmentExpense | filed 2026-11-03 | 0000320193-26-000026
roe: 151.9% | NetIncomeLoss / StockholdersEquity × 100 (derived)
owner_earnings: 98,767 | NetCashProvidedByUsedInOperatingActivities - PaymentsToAcquirePropertyPlantAndEquipment (derived)

Fiscal year end: 2026-09-26
revenue: 478,834 | RevenueFromContractWithCustomerExcludingAssessedTax | filed 2026-11-03 | 0000320193-26-000026
net_income: 132,175 | NetIncomeLoss | filed 2026-11-03 | 0000320193-26-000026
operating_cash_flow: 145,097 | NetCashProvidedByUsedInOperatingActivities | filed 2026-11-03 | 0000320193-26-000026
capital_spending: 9,041 | PaymentsToAcquirePropertyPlantAndEquipment | filed 2026-11-03 | 0000320193-26-000026
equity: 112,093 | StockholdersEquity | filed 2026-11-03 | 0000320193-26-000026
liabilities: 292,455 | Liabilities | filed 2026-11-03 | 0000320193-26-000026
research_and_development: 45,765 | ResearchAndDevelopmentExpense | filed 2026-11-03 | 0000320193-26-000026
roe: 117.9% | NetIncomeLoss / StockholdersEquity × 100 (derived)
owner_earnings: 136,056 | NetCashProvidedByUsedInOperatingActivities - PaymentsToAcquirePropertyPlantAndEquipment (derived)
ROE of 15% or more every year: pass
Owner earnings positive every year: pass
Owner earnings grew, first year to last: pass

Panel evidence
Growth threshold: 15%
Revenue growth a year: 4.97%
2022-09-24 | R&D / revenue: 6.66% | Liabilities / equity: 5.96
2023-09-30 | R&D / revenue: 7.80% | Liabilities / equity: 4.67
2024-09-28 | R&D / revenue: 8.02% | Liabilities / equity: 5.41
2025-09-27 | R&D / revenue: 8.30% | Liabilities / equity: 3.87
2026-09-26 | R&D / revenue: 9.56% | Liabilities / equity: 2.61
Buffett: 3 pass; 0 fail; 0 not known — screen passes
ROE of 15% or more every year: pass
Owner earnings positive every year: pass
Owner earnings grew, first year to last: pass
Cathie Wood: 1 pass; 1 fail; 0 not known — screen fails
Revenue grew 15% or more a year, first year to last: fail
R&D 5% or more of revenue, latest year: pass
Burry: 0 pass; 2 fail; 0 not known — screen fails
Operating cash flow at least net income every year: fail
Liabilities no more than twice equity, latest year: fail
```

## Method sources

- [SEC API](https://www.sec.gov/search-filings/edgar-application-programming-interfaces)
- [Streamlit columns](https://docs.streamlit.io/develop/api-reference/layout/st.columns)
- [Wood philosophy](https://github.com/CinderZhang/FAskills/blob/main/financial-researcher/experts/cathie_wood.md)
- [Burry philosophy](https://github.com/CinderZhang/FAskills/blob/main/financial-researcher/experts/michael_burry.md)
- [Buffett philosophy](https://github.com/CinderZhang/FAskills/blob/main/financial-researcher/experts/warren_buffett.md)
