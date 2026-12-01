import copy
import json
from pathlib import Path
import unittest
from panel import *
ROOT = Path(__file__).parent
class PanelTests(unittest.TestCase):
    def setUp(self):
        self.result = json.loads((ROOT / 'outputs/COST.json').read_text())
    def test_known_answer_and_probe(self):
        r = self.result
        self.assertEqual([x['fiscal_year_end'] for x in r['rows']], ['2022-08-28','2023-09-03','2024-09-01','2025-08-31','2026-08-30'])
        self.assertEqual(f"{revenue_growth(r['rows']):.2f}", '7.51')
        self.assertEqual([f"{ratio(value(x,'liabilities'),value(x,'equity')):.2f}" for x in r['rows']], ['2.11','1.75','1.96','1.64','1.49'])
        p = panel_checks(r)
        self.assertEqual(list(p['Buffett'].values()), ['pass'] * 3)
        self.assertEqual(list(p['Cathie Wood'].values()), ['fail', UNKNOWN])
        self.assertEqual(list(p['Burry'].values()), ['pass'] * 2)
        self.assertEqual(list(cathie_checks(r['rows'], 5).values()), ['pass', UNKNOWN])
    def test_missing_and_invalid_denominators(self):
        r = copy.deepcopy(self.result['rows'])
        r[-1]['equity']['value'] = 0
        self.assertEqual(list(burry_checks(r).values())[-1], UNKNOWN)
        r[0]['operating_cash_flow']['value'] = 'not found'
        self.assertEqual(list(burry_checks(r).values())[0], UNKNOWN)
        r[0]['revenue']['value'] = 0
        self.assertEqual(revenue_growth(r), UNKNOWN)
        self.assertEqual(list(cathie_checks([]).values()), [UNKNOWN, UNKNOWN])
    def test_each_memo_is_audited(self):
        memos = {name: (ROOT / f'outputs/COST_{slug}_memo.md').read_text() for name, slug in zip(INVESTORS, SLUGS)}
        printed = printed_report(self.result)
        self.assertFalse(any(audit_memos(memos, printed).values()))
        for name in INVESTORS:
            altered = dict(memos)
            altered[name] += '\n987654321.123%'
            self.assertIn('987654321.123%', audit_memos(altered, printed)[name])
if __name__ == '__main__':
    unittest.main()
