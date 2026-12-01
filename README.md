# Lab 19 — Legend Panel

When three investors' skills read the same 10-K facts, where do they agree, where do they split — and would you trust the panel?

Standalone setup after downloading this Lab19 folder:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m streamlit run app.py --server.port 8519
.venv/bin/python -m unittest -v test_panel.py
.venv/bin/python verify_submission.py
```

The app preserves Lab18's chart, fact table, tags, provenance, memo editing, download and saved personal decision. It adds seven checks, three screen verdicts, side-by-side model-authored educational memos, fingerprint warnings and a numeric audit across every memo. It does not call an LLM automatically. After refreshing facts, invoke each skill to independently write its memo and fingerprint. Missing memos leave the audit incomplete.

`edgar.py` preserves Lab18's ordered tags, annual-flow filter, five fiscal dates and latest filing selection. Only `Liabilities` and `ResearchAndDevelopmentExpense` were added. Those new tags cannot shift the original fiscal-date selection. `panel.py` calculates all new metrics; `cathie_checks` is the function for the student's unaided explanation. Liabilities/equity requires positive equity. CAGR uses the specified fourth root and positive starting revenue. Missing inputs stay unknown, never zero. Checks use full precision; evidence displays rounded values.

To download a new company with your real SEC contact header:

```sh
export SEC_USER_AGENT='Your Name your.real@email.edu'
.venv/bin/python edgar.py TICKER --output outputs
.venv/bin/python panel.py TICKER --raw outputs/TICKER_raw.json --output outputs
```

`panel.py --raw` recomputes an existing response and explicitly labels it as such; its computation timestamp is not evidence of a fresh download. Raw responses are excluded from Git; preserve a local copy for reproducibility. The COST run uses the SEC response saved for Lab18 on November 3, not instructor values as inputs.

COST matches all supplied checks and all five liabilities/equity ratios. At the baseline, Wood growth fails at 7.51% and R&D is unknown. The 5% probe changes only growth to pass. Baseline memos remain visible with a warning during the probe. The student's retained threshold and reason are saved under Wood's memo. Baseline is a classroom default, not an independently selected student policy.

Three personas disagree because the checks emphasize profitability and owner cash, growth and reinvestment, or earnings cash backing and leverage. Agreement is correlated evidence: every lens shares the same source and extraction logic. These simplified checks are not the investors' full methods. Numeric-token matching cannot prove that a number supports a claim, and no price valuation is performed.

## Sources

- [Wood philosophy, read-only adaptation](https://github.com/CinderZhang/FAskills/blob/main/financial-researcher/experts/cathie_wood.md)
- [Burry philosophy, read-only adaptation](https://github.com/CinderZhang/FAskills/blob/main/financial-researcher/experts/michael_burry.md)
- [Buffett philosophy](https://github.com/CinderZhang/FAskills/blob/main/financial-researcher/experts/warren_buffett.md)
- [SEC API documentation](https://www.sec.gov/search-filings/edgar-application-programming-interfaces)
- [Streamlit side-by-side columns](https://docs.streamlit.io/develop/api-reference/layout/st.columns)

The broader FAskills plugin is not installed. These are local lab adaptations using its philosophy pages and the lab's exact checks, without paid data, price targets or projections.

## Student choices and submission

See [submission.md](submission.md) for the saved threshold and trust choices, both panel tables, and the reported partner-work status. COST and AAPL facts and all six memos are included, so the app can display the saved runs without another download. GitHub upload is handled by the student.
