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

[Printed facts and calculations](outputs/COST_facts.md) · [Buffett memo](outputs/COST_buffett_memo.md) · [Wood memo](outputs/COST_cathie-wood_memo.md) · [Burry memo](outputs/COST_burry_memo.md)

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

[Printed facts and calculations](outputs/AAPL_facts.md) · [Buffett memo](outputs/AAPL_buffett_memo.md) · [Wood memo](outputs/AAPL_cathie-wood_memo.md) · [Burry memo](outputs/AAPL_burry_memo.md)

Revenue CAGR is 4.97%, so Apple fails growth at both the original 15% and probed 5%. Latest R&D/revenue is 9.56%, which passes. Burry’s cash check fails because fiscal 2025 operating cash flow of 111,482 is below net income of 112,010 USD millions. Latest liabilities/equity is 2.61, which also fails. No missing inputs were filled with guesses.

## My retained threshold

I kept 15% because this lens is supposed to identify unusually fast growth, even if strong mature companies fail.

## My screening decision

Only with a condition: I would use the panel to flag companies for research, then verify the filings and investigate failed or unknown checks.

## Partner work

I reported completing the partner decisions in person. I selected the following AI-provided examples to summarize the discussion; they are not a verbatim transcript or independently verified partner statements.

### Bull case

Apple passes all three Buffett checks, showing consistent profitability and positive owner earnings. Owner earnings increased from the first year to the last, supporting its ability to generate cash.

### Bear case

Apple’s operating cash flow fell below net income in fiscal 2025, failing Burry’s every-year requirement. Strong Buffett results do not erase that failure or the leverage concern.

### Reflection

The panel showed different strengths and weaknesses rather than a single answer. Lowering the growth threshold helped COST pass that check, but Apple still failed at 4.97%, showing that the effect depends on the company.

No partner name or separate no-AI code-explanation completion is asserted here.

## Verification and AI use

AI helped implement the code and write the labeled investor simulations. I selected the threshold and trust wording from AI-provided examples. The panel uses shared facts and explicit checks, not independent evidence from three sources. All six memos pass the printed-number audit; an injected unprinted number is flagged in each. The audit checks tokens, not the truth of a claim. See verify_submission.py for the repeatable saved-run checks.

I will upload the files and submit the actual GitHub links myself.
