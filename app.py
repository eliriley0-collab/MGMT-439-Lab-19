"""Run: python -m streamlit run app.py"""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parent
from panel import INVESTORS, SLUGS, panel_checks, verdict, printed_report, audit_memos, save_result
from edgar import TAGS, display, report_text, unsupported_numbers

st.set_page_config(page_title='Legend panel', layout='wide')
st.title('Legend panel')
st.caption('Data from SEC EDGAR; built with AI help, a learning demonstration, not investment advice.')
ticker = st.text_input('Ticker', 'COST').strip().upper()
if not re.fullmatch(r'[A-Z0-9.-]{1,12}', ticker):
    st.info('Enter a valid ticker.')
    st.stop()
user_agent = st.text_input('SEC User-Agent: your name and email', os.getenv('SEC_USER_AGENT', ''))
output = ROOT / 'outputs'
# Expand the submitted evidence bundle once; edits then persist in outputs/.
output.mkdir(exist_ok=True)
for name, content in json.loads((ROOT / 'data.json').read_text()).items():
    target = output / name
    if not target.exists():
        target.write_text(content)
if st.button('Download current SEC facts'):
    with st.spinner('Fetching SEC facts…'):
        run = subprocess.run([sys.executable, str(ROOT / 'edgar.py'), ticker,
                              '--output', str(output), '--user-agent', user_agent], capture_output=True, text=True)
    if run.returncode:
        st.error(run.stderr)
    else:
        save_result(json.loads((output / f'{ticker}.json').read_text()), output)
        st.success('Facts saved. Ask each skill to write its own memo for this new run.')
data_path = output / f'{ticker}.json'
if not data_path.exists():
    st.info('Download facts first. Then ask Codex to use $buffett-edgar on this ticker.')
    st.stop()
result = json.loads(data_path.read_text())
st.caption(f"{result['company']} · computed/retrieved {result['retrieved_at']}")
st.caption(result.get('retrieval_note', 'Fresh SEC download.'))
st.markdown(f"[SEC company facts]({result['source']})")
rows = result['rows']
chart = pd.DataFrame([{'Fiscal year end': r['fiscal_year_end'], **{
    k.replace('_', ' ').title(): r[k]['value'] / 1_000_000 if isinstance(r[k]['value'], (int, float)) else None
    for k in ('owner_earnings', 'net_income')}} for r in rows]).set_index('Fiscal year end')
st.line_chart(chart, x_label='Fiscal year end', y_label='USD millions')
st.caption('Missing values remain gaps; the chart does not substitute zero.')
table = []
for row in rows:
    record = {'Fiscal year end': row['fiscal_year_end']}
    for metric in list(TAGS) + ['roe', 'owner_earnings']:
        record[metric] = display(row[metric]['value'], metric == 'roe')
        record[metric + ' tag'] = row[metric]['tag']
    table.append(record)
st.dataframe(pd.DataFrame(table), hide_index=True)
st.caption('USD millions; ROE percent. Scroll horizontally for tags.')
threshold = st.selectbox('Cathie Wood growth threshold (%) — probe', [15.0, 5.0])
printed = printed_report(result, threshold)
checks = panel_checks(result, threshold)
st.table(pd.DataFrame([{'Investor': investor, 'Check': check, 'Result': status}
    for investor, items in checks.items() for check, status in items.items()]))
with st.expander('Filing provenance and exact script output'):
    st.code(printed)
    st.json(result)
memos = {}
for column, investor, slug in zip(st.columns(3), INVESTORS, SLUGS):
    with column:
        st.subheader(investor)
        st.write(verdict(checks[investor]))
        memo_path = output / f'{ticker}_{slug}_memo.md'
        stamp = memo_path.with_suffix('.sha256')
        if memo_path.exists():
            expected = hashlib.sha256(data_path.read_bytes()).hexdigest()
            if not stamp.exists() or stamp.read_text().strip() != expected:
                st.warning('Memo is stale or unverified. Regenerate it with its skill.')
            memo = st.text_area('Memo — editable numeric probe', memo_path.read_text(), height=320, key=ticker + slug)
            memos[investor] = memo
            st.markdown(memo)
            if threshold != 15.0 and investor == 'Cathie Wood':
                st.warning('Probe changed the checks; the saved memo uses the baseline threshold.')
            if st.button('Save memo edits', key='save' + slug):
                memo_path.write_text(memo)
            st.download_button('Download memo', memo, file_name=memo_path.name, key='download' + slug)
        else:
            st.info(f'Ask the {investor} skill to write {memo_path.name} from the printed report.')
        if investor == 'Cathie Wood':
            note_path = output / f'{ticker}_threshold.md'
            note = st.text_input('Threshold you keep and why (your own line)', note_path.read_text() if note_path.exists() else '')
            if st.button('Save threshold choice'):
                note_path.write_text(note + '\n')
flags = audit_memos(memos, printed)
if any(flags.values()):
    st.error('Unprinted numbers across memos: ' + '; '.join(f'{name}: {", ".join(tokens)}' for name, tokens in flags.items() if tokens))
elif len(memos) == 3:
    st.success('All three memos: every numeric token appears in the printed report.')
else:
    st.warning('Numeric audit incomplete: one or more memos are missing.')
st.caption('Token matches do not verify the claim, units or period. Shared data means shared data errors; these are simplified educational lenses.')
decision_path = output / f'{ticker}_decision.md'
decision = st.text_input('Your decision: do you trust the verdict, and why?', decision_path.read_text() if decision_path.exists() else '')
if st.button('Save my decision'):
    decision_path.write_text(decision + '\n')
    st.success('Your decision saved.')
