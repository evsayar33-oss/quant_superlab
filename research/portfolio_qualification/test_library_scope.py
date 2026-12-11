import unittest
from research.portfolio_qualification import library_scope as s


class ScopeTests(unittest.TestCase):
    def fixture(self):
        known = set(s.SCANNERS) | s.RETIRED | {'private', 'active'}
        projects = [{'repo': r, 'status': 'PUBLIC_SOURCE_LOCATORS'} for r in known]
        rows = [{'repo': 'active'}]
        for r in s.SCANNERS:
            rows.extend({'repo': r, 'kind': 'git_blob', 'ref': 'fsi-state', 'path': p}
                        for p in ('latest.json', 'checkpoint.json', 'receipts/2026-12/a.json'))
        return {'projects': projects, 'sources': rows}, known

    def test_retired_pins_preserved(self):
        old = {'sources': [{'repo': 'bist_orderflow_quant', 'commit': 'a'*40, 'path': 'x'}],
               'capacity_series': {'bist_orderflow_quant:bytes': [{'bytes': 5}], 'active:bytes': []}}
        pins, series = s.retired_snapshot('bist_orderflow_quant', old)
        self.assertEqual(pins, old['sources'])
        self.assertEqual(set(series), {'bist_orderflow_quant:bytes'})
        self.assertIsNone(s.retired_snapshot('active', old))
        self.assertIsNone(s.retired_snapshot('h054_spot_bot', None))

    def test_active_index_and_private(self):
        data, known = self.fixture()
        s.verify_active_index(data, known, {'private'})
        data['sources'].append({'repo': 'private'})
        with self.assertRaisesRegex(ValueError, 'PRIVATE'):
            s.verify_active_index(data, known, {'private'})

    def test_missing_and_stale_scanner_receipts(self):
        data, known = self.fixture()
        data['sources'][-1]['stale_last_verified'] = True
        with self.assertRaisesRegex(ValueError, 'RECEIPT_MISSING'):
            s.verify_active_index(data, known, {'private'})

    def test_missing_active_project(self):
        data, known = self.fixture()
        data['sources'] = data['sources'][1:]
        with self.assertRaisesRegex(ValueError, 'ACTIVE_SOURCE_INCOMPLETE'):
            s.verify_active_index(data, known, {'private'})


if __name__ == '__main__':
    unittest.main()
