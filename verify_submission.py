"""Offline verification of both submitted runs and every saved memo."""
import hashlib
import json
from pathlib import Path
from panel import INVESTORS, SLUGS, audit_memos, printed_report, panel_checks
import tempfile
BUNDLE_ROOT = Path(__file__).parent
_TEMP = tempfile.TemporaryDirectory()
ROOT = Path(_TEMP.name)
(ROOT / 'outputs').mkdir()
for name, content in json.loads((BUNDLE_ROOT / 'data.json').read_text()).items():
    (ROOT / 'outputs' / name).write_text(content)

def verify():
    expected = {
        'COST': [['pass'] * 3, ['fail', 'not known'], ['pass'] * 2],
        'AAPL': [['pass'] * 3, ['fail', 'pass'], ['fail'] * 2],
    }
    for ticker in expected:
        path = ROOT / f'outputs/{ticker}.json'
        result = json.loads(path.read_text())
        report = printed_report(result)
        assert (ROOT / f'outputs/{ticker}_facts.md').read_text() == report, 'Saved report differs from calculations'
        assert [list(c.values()) for c in panel_checks(result).values()] == expected[ticker]
        memos = {}
        for investor, slug in zip(INVESTORS, SLUGS):
            memo_path = ROOT / f'outputs/{ticker}_{slug}_memo.md'
            memos[investor] = memo_path.read_text()
            assert memo_path.with_suffix('.sha256').read_text().strip() == hashlib.sha256(path.read_bytes()).hexdigest()
        assert not any(audit_memos(memos, report).values())
        for investor in INVESTORS:
            probe = dict(memos)
            probe[investor] += ' 987654321.123%'
            assert '987654321.123%' in audit_memos(probe, report)[investor]
        assert (ROOT / f'outputs/{ticker}_threshold.md').read_text().startswith('I kept 15%')
        assert (ROOT / f'outputs/{ticker}_decision.md').read_text().startswith('Only with a condition:')
        print(ticker + ': calculations, printed report, all memo numbers, fingerprints, individual flag probes and student choices pass')
if __name__ == '__main__':
    verify()
