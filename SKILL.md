---
name: cathie-wood-edgar
description: Apply the Lab 19 Cathie Wood growth and research-intensity checks to five years of shared SEC 10-K facts and write a numerically audited educational memo. Excludes forecasts and price valuation.
---

Use the Lab19 app's shared facts and `panel.py`, never a separate provider. Run `panel.py TICKER --raw PATH --output outputs` from Lab19 after the existing EDGAR downloader has saved the SEC response. Preserve Lab18's annual periods, ordered tags, latest filing selection and missing values. Read TICKER_facts.md and TICKER.json before writing.

`cathie_checks` computes revenue CAGR as `(last / first) ** (1/4) - 1` for five annual rows, with a baseline threshold of 15%, and latest ResearchAndDevelopmentExpense / revenue at least 5%. Missing inputs remain not known; missing R&D is never zero. Nonpositive starting revenue or denominator makes the relevant ratio unknown. The app offers a 5% growth probe. Keep the baseline unless the student chooses otherwise; never supply the student's threshold-choice explanation.

Write outputs/TICKER_cathie-wood_memo.md as a clearly labeled Cathie Wood-style educational simulation, not her actual opinion. Judge innovation-screen fit from the code's checks, noting that R&D intensity and historical growth alone cannot prove disruption or future adoption. Use only financial numbers printed in printed_report, with identical precision and units; no forecasts, price targets or qualitative company claims absent from evidence. Independently author the memo without reading the other investor memos. Report missing data explicitly and never turn unknown into fail.

Run `unsupported_numbers(memo, printed_report(result))` and resolve every flag. Save TICKER_cathie-wood_memo.sha256 with the SHA-256 of the facts JSON. The token audit does not validate claims. Leave partner work, no-AI explanation, personal trust decision and reflection to the student.

Read-only philosophy adaptation: https://github.com/CinderZhang/FAskills/blob/main/financial-researcher/experts/cathie_wood.md . Use its innovation and reinvestment emphasis; the lab overrides its forecasting, data providers and scoring. Do not install the plugin or use paid sources.
