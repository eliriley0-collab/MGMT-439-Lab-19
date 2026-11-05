"""Keyless SEC facts; all financial calculations live here, never in the model."""
import argparse
from datetime import date, datetime, timezone
from decimal import Decimal
import json
import os
from pathlib import Path
import re
import time
from urllib.request import Request, urlopen

TAGS = {
    'revenue': ['RevenueFromContractWithCustomerExcludingAssessedTax', 'Revenues'],
    'net_income': ['NetIncomeLoss'],
    'operating_cash_flow': ['NetCashProvidedByUsedInOperatingActivities'],
    'capital_spending': ['PaymentsToAcquirePropertyPlantAndEquipment', 'PaymentsToAcquireProductiveAssets'],
    'equity': ['StockholdersEquity'],
}
BASE_TAGS = tuple(TAGS)
TAGS.update({'liabilities': ['Liabilities'], 'research_and_development': ['ResearchAndDevelopmentExpense']})
MISSING = 'not found'
UNKNOWN = 'not known'


def download(url, user_agent):
    if not re.search(r'\S+@\S+\.\S+', user_agent) or len(user_agent.split()) < 2:
        raise ValueError('Set SEC_USER_AGENT to your real name and contact email.')
    time.sleep(0.2)  # comfortably below SEC's request limit
    request = Request(url, headers={'User-Agent': user_agent, 'Accept': 'application/json'})
    with urlopen(request, timeout=45) as response:
        return json.load(response)


def annual(fact):
    """Include 52/53-week years; exclude quarters and year-to-date periods."""
    if fact.get('form') != '10-K' or not fact.get('start'):
        return False
    days = (date.fromisoformat(fact['end']) - date.fromisoformat(fact['start'])).days
    return 350 <= days <= 380


def pick(facts, tags, end, instant=False):
    for tag in tags:  # tag priority is explicit, not inferred by the model
        candidates = [f for f in facts.get(tag, {}).get('units', {}).get('USD', [])
                      if f.get('form') == '10-K' and f.get('end') == end
                      and (not f.get('start') if instant else annual(f))]
        if candidates:
            f = max(candidates, key=lambda x: (x.get('filed', ''), x.get('accn', '')))
            return {'value': f['val'], 'tag': tag, 'filed': f.get('filed'),
                    'accession': f.get('accn'), 'start': f.get('start'), 'end': end}
    return {'value': MISSING, 'tag': MISSING, 'attempted_tags': tags}


def year_row(facts, end):
    """Explain this function line by line with your partner, without AI."""
    row = {'fiscal_year_end': end}
    for metric, tags in TAGS.items():
        row[metric] = pick(facts, tags, end, instant=(metric in ('equity', 'liabilities')))
    income = row['net_income']['value']
    equity = row['equity']['value']
    cash = row['operating_cash_flow']['value']
    capex = row['capital_spending']['value']
    roe = UNKNOWN
    if isinstance(income, (int, float)) and isinstance(equity, (int, float)) and equity > 0:
        roe = float(Decimal(str(income)) / Decimal(str(equity)) * 100)
    owner = cash - capex if all(isinstance(v, (int, float)) for v in (cash, capex)) else MISSING
    row['roe'] = {'value': roe, 'tag': 'NetIncomeLoss / StockholdersEquity × 100 (derived)'}
    row['owner_earnings'] = {'value': owner, 'tag': row['operating_cash_flow']['tag'] + ' - ' + row['capital_spending']['tag'] + ' (derived)'}
    return row


def checks(rows):
    def every(metric, predicate):
        values = [r[metric]['value'] for r in rows]
        if len(values) != 5 or any(not isinstance(v, (int, float)) for v in values):
            return UNKNOWN
        return 'pass' if all(predicate(v) for v in values) else 'fail'
    owner = [r['owner_earnings']['value'] for r in rows]
    growth = UNKNOWN
    if len(owner) == 5 and all(isinstance(v, (int, float)) for v in owner):
        growth = 'pass' if owner[-1] > owner[0] else 'fail'
    return {'ROE of 15% or more every year': every('roe', lambda v: v >= 15),
            'Owner earnings positive every year': every('owner_earnings', lambda v: v > 0),
            'Owner earnings grew, first year to last': growth}


def analyze(company, ticker):
    facts = company['facts']['us-gaap']
    # fp/FY and fy describe the containing filing, not comparative fact periods.
    # Annual durations across the required flow tags establish fiscal end dates.
    ends = sorted({f['end'] for metric in BASE_TAGS if metric != 'equity' for tags in [TAGS[metric]]
                   for tag in tags for f in facts.get(tag, {}).get('units', {}).get('USD', [])
                   if annual(f)})[-5:]
    rows = [year_row(facts, end) for end in ends]
    return {'ticker': ticker, 'company': company.get('entityName'), 'cik': company['cik'],
            'retrieved_at': datetime.now(timezone.utc).isoformat(), 'rows': rows, 'checks': checks(rows)}


def display(value, percent=False):
    if isinstance(value, str):
        return value
    return f'{value:.1f}%' if percent else f'{value / 1_000_000:,.3f}'.rstrip('0').rstrip('.')


def report_text(result):
    lines = [f"# {result['ticker']} — {result['company']}", 'USD millions; ROE percent. Data: SEC EDGAR.',
             f"Computed/retrieved: {result['retrieved_at']}", result.get('retrieval_note', 'Fresh SEC download.')]
    for row in result['rows']:
        lines.append('\nFiscal year end: ' + row['fiscal_year_end'])
        for metric in list(TAGS) + ['roe', 'owner_earnings']:
            item = row[metric]
            lines.append(f"{metric}: {display(item['value'], metric == 'roe')} | {item['tag']}"
                         + (f" | filed {item['filed']} | {item['accession']}" if item.get('filed') else ''))
    lines.extend(f'{name}: {status}' for name, status in result['checks'].items())
    return '\n'.join(lines) + '\n'


NUMBER = re.compile(r'[-+−]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?(?:[eE][-+]?\d+)?%?')


def unsupported_numbers(memo, printed):
    # Exact printed tokens, including % and decimal precision. No substring matches.
    allowed = {m.group() for m in NUMBER.finditer(printed)}
    return sorted({m.group() for m in NUMBER.finditer(memo)} - allowed)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('ticker')
    parser.add_argument('--output', type=Path, default=Path('outputs'))
    parser.add_argument('--user-agent', default=os.getenv('SEC_USER_AGENT', ''))
    args = parser.parse_args()
    ticker = args.ticker.upper()
    if not re.fullmatch(r'[A-Z0-9.-]{1,12}', ticker):
        parser.error('Invalid ticker')
    companies = download('https://www.sec.gov/files/company_tickers.json', args.user_agent)
    match = next((c for c in companies.values() if c['ticker'].upper() == ticker), None)
    if match is None:
        parser.error('Ticker not found in SEC ticker map')
    url = f"https://data.sec.gov/api/xbrl/companyfacts/CIK{int(match['cik_str']):010d}.json"
    company = download(url, args.user_agent)
    result = analyze(company, ticker)
    result['source'] = url
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / f'{ticker}_raw.json').write_text(json.dumps(company))
    (args.output / f'{ticker}.json').write_text(json.dumps(result, indent=2))
    printed = report_text(result)
    (args.output / f'{ticker}_facts.md').write_text(printed)
    print(printed)


if __name__ == '__main__':
    main()
