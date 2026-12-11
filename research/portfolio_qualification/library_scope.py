"""Library-only portfolio scope; historical pins are not live observations."""
SCANNERS = ('bist_scanner', 'US_SCANNER')
RETIRED = frozenset(('bist_orderflow_quant', 'h054_spot_bot'))


def retired_snapshot(repo, previous):
    if repo not in RETIRED or previous is None:
        return None
    pins = [dict(s) for s in previous.get('sources', ()) if s.get('repo') == repo]
    series = {k: v for k, v in previous.get('capacity_series', {}).items()
              if k.startswith(repo + ':')}
    return pins, series


def verify_active_index(result, known, private):
    active = set(known) - set(private) - RETIRED
    projects = {p['repo']: p['status'] for p in result['projects']}
    sources = result['sources']
    if set(projects) != set(known) or len(result['projects']) != len(projects):
        raise ValueError('INDEX_PROJECT_SCOPE_MISMATCH')
    if any(s['repo'] not in known or s['repo'] in private for s in sources):
        raise ValueError('INDEX_PRIVATE_OR_UNKNOWN_SOURCE')
    current = {s['repo'] for s in sources if not s.get('stale_last_verified')}
    if not active <= current or any(projects[r] != 'PUBLIC_SOURCE_LOCATORS' for r in active):
        raise ValueError('INDEX_ACTIVE_SOURCE_INCOMPLETE')
    for repo in SCANNERS:
        rows = [s for s in sources if s['repo'] == repo and s.get('ref') == 'fsi-state'
                and not s.get('stale_last_verified') and s.get('kind') == 'git_blob']
        if not {'latest.json', 'checkpoint.json'} <= {s.get('path') for s in rows}:
            raise ValueError('INDEX_SCANNER_CHECKPOINT_INCOMPLETE')
        if not any(s.get('path', '').startswith('receipts/') for s in rows):
            raise ValueError('INDEX_SCANNER_RECEIPT_MISSING')
