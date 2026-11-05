"""Three lenses sharing one SEC facts object. All arithmetic happens here."""
import argparse
import json
from pathlib import Path
from edgar import analyze, checks as buffett_checks, report_text, unsupported_numbers, UNKNOWN
INVESTORS = ('Buffett', 'Cathie Wood', 'Burry')
SLUGS = ('buffett', 'cathie-wood', 'burry')
def numeric(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)
def value(row, key):
    return row.get(key, {}).get('value', 'not found')
def ratio(a, b):
    return a / b if numeric(a) and numeric(b) and b > 0 else UNKNOWN
def revenue_growth(rows):
    if len(rows) != 5:
        return UNKNOWN
    first, last = value(rows[0], 'revenue'), value(rows[-1], 'revenue')
    if not numeric(first) or not numeric(last) or first <= 0 or last < 0:
        return UNKNOWN
    return ((last / first) ** (1 / 4) - 1) * 100
def status(v, predicate):
    return ('pass' if predicate(v) else 'fail') if numeric(v) else UNKNOWN
def cathie_checks(rows, growth_threshold=15.0):
    """Partner exercise: explain this function yourself, without AI."""
    growth = revenue_growth(rows)
    latest = rows[-1] if rows else {}
    rd = ratio(value(latest, 'research_and_development'), value(latest, 'revenue'))
    return {f'Revenue grew {growth_threshold:g}% or more a year, first year to last':
            status(growth, lambda v: v >= growth_threshold),
            'R&D 5% or more of revenue, latest year': status(rd, lambda v: v >= .05)}
def burry_checks(rows):
    pairs = [(value(r, 'operating_cash_flow'), value(r, 'net_income')) for r in rows]
    cash = UNKNOWN
    if len(pairs) == 5 and all(numeric(a) and numeric(b) for a, b in pairs):
        cash = 'pass' if all(a >= b for a, b in pairs) else 'fail'
    latest = rows[-1] if rows else {}
    leverage = ratio(value(latest, 'liabilities'), value(latest, 'equity'))
    return {'Operating cash flow at least net income every year': cash,
            'Liabilities no more than twice equity, latest year': status(leverage, lambda v: v <= 2)}
def panel_checks(result, threshold=15.0):
    rows = result['rows']
    return dict(zip(INVESTORS, (buffett_checks(rows), cathie_checks(rows, threshold), burry_checks(rows))))
def verdict(checks):
    values = list(checks.values())
    return f"{values.count('pass')} pass; {values.count('fail')} fail; {values.count(UNKNOWN)} not known — " + (
        'screen fails' if 'fail' in values else 'incomplete' if UNKNOWN in values else 'screen passes')
def percent(v):
    return f'{v:.2f}%' if numeric(v) else v
def printed_report(result, threshold=15.0):
    lines = [report_text(result), 'Panel evidence', f'Growth threshold: {threshold:g}%',
             'Revenue growth a year: ' + percent(revenue_growth(result['rows']))]
    for r in result['rows']:
        rd = ratio(value(r, 'research_and_development'), value(r, 'revenue'))
        lev = ratio(value(r, 'liabilities'), value(r, 'equity'))
        lev_text = f'{lev:.2f}' if numeric(lev) else lev
        lines.append(f"{r['fiscal_year_end']} | R&D / revenue: {percent(rd * 100) if numeric(rd) else rd} | Liabilities / equity: {lev_text}")
    for investor, checks in panel_checks(result, threshold).items():
        lines.extend([investor + ': ' + verdict(checks), *[f'{k}: {v}' for k, v in checks.items()]])
    return '\n'.join(lines) + '\n'
def audit_memos(memos, report):
    return {name: unsupported_numbers(memo, report) for name, memo in memos.items()}
def save_result(result, output):
    output.mkdir(parents=True, exist_ok=True)
    (output / (result['ticker'] + '.json')).write_text(json.dumps(result, indent=2))
    printed = printed_report(result)
    (output / (result['ticker'] + '_facts.md')).write_text(printed)
    print(printed)
def main():
    p = argparse.ArgumentParser()
    p.add_argument('ticker')
    p.add_argument('--raw', type=Path, required=True)
    p.add_argument('--output', type=Path, default=Path(__file__).parent / 'outputs')
    a = p.parse_args()
    raw = json.loads(a.raw.read_text())
    result = analyze(raw, a.ticker.upper())
    result['source'] = f"https://data.sec.gov/api/xbrl/companyfacts/CIK{int(raw['cik']):010d}.json"
    result['raw_source_file'] = str(a.raw.resolve())
    result['retrieval_note'] = 'Recomputed from saved SEC response; computation timestamp is not a fresh download.'
    save_result(result, a.output)
if __name__ == '__main__':
    main()
