#!/usr/bin/env python3
"""Audit pinned author reports; never execute a search or manufacture stdout."""
from pathlib import Path
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parent
REPO = 'awdawmip/enterprise-math'
COMMIT = 'fb6294771c56509b0c75a1ef0016a0df10b3b8d7'
SCIENCE = 'd84bd940cfb093cdc60e569f15cad58772a51dca'
DIRECTORY = 'research_checks/T6_P13_HIGH_Q_SIDE_SIGNATURE_20261129'
ORDER = [
 'CARRY_LIFTED_SLAB_20261129', 'RANK_CARRY_10M_20261129',
 'RANK_CARRY_NEXT_1710_20261129', 'PACKED_RIGHT_1800_20261129',
 'PACKED_100M_1810_20261129', 'PACKED_NEXT_1M_1900_20261129',
 'PACKED_NEXT_10M_1910_20261129', 'PACKED_NEXT_20M_1920_20261129',
 'PACKED_NEXT_40M_1930_20261129', 'PACKED_NEXT_40M_2000_20261129',
 'PACKED_NEXT_40M_2010_20261129', 'PACKED_NEXT_40M_2014_20261129',
 'PACKED_NEXT_40M_2015_20261129', 'PACKED_NEXT_40M_2100_20261129',
 'PACKED_NEXT_40M_2101_20261129', 'PACKED_NEXT_40M_2200_20261129',
 'PACKED_NEXT_40M_2201_20261129', 'PACKED_NEXT_80M_2300_20261129',
 'PACKED_RECOVER_80M_0100_20261130', 'PACKED_NEXT_40M_0101_20261130',
]
NAMES = ['Q18_10_8_' + suffix + '.md' for suffix in ORDER]
LISTING = {row['name']: row for row in json.loads((ROOT/'source_listing.json').read_bytes())}
assert set(NAMES) == set(LISTING)
TOTAL_RIGHT = 1615733203
LEFT = 186722182
VISITS = 346979387

def sha256(data):
    return hashlib.sha256(data).hexdigest()

def git_blob(data):
    return hashlib.sha1(b'blob ' + str(len(data)).encode('ascii') + b'\0' + data).hexdigest()

def segment(lo, hi, right, index, h, left, visits, h_hits, lifted, valid, excerpt, kind):
    row = dict(zip(['right_rank_start', 'right_rank_end_exclusive', 'reported_right_count',
                    'reported_carry_index_entries', 'reported_distinct_h', 'reported_left_count',
                    'reported_left_visits', 'reported_h_hits', 'reported_lifted_key_hits',
                    'reported_valid'], map(int, [lo, hi, right, index, h, left, visits, h_hits, lifted, valid])))
    assert row['reported_right_count'] == row['right_rank_end_exclusive'] - row['right_rank_start']
    assert row['reported_left_count'] == LEFT and row['reported_left_visits'] == VISITS
    assert row['reported_valid'] == 0
    row.update(reported_complete=True, reported_exit_code=0,
               evidence_kind=kind, exact_report_excerpt=excerpt,
               independent_full_join_rerun_in_this_audit=False)
    return row

block_pattern = re.compile(
    r'RANK (\d+) (\d+) TOTAL (\d+)\nRIGHT (\d+) INDEX (\d+) H (\d+)\n'
    r'LEFT (\d+) VISITS (\d+) H_HITS (\d+) LIFTED_KEY_HITS (\d+) VALID (\d+)\nCOMPLETE')
reports, intervals = [], []
for n, name in enumerate(NAMES, 1):
    data = (ROOT/name).read_bytes()
    text = data.decode('utf-8')
    observed = LISTING[name]
    assert len(data) == observed['size']
    assert git_blob(data) == observed['sha']
    assert 'UNREVIEWED / NOT_ADMITTED' in text and SCIENCE in text
    assert 'EM-DIRECT-D03BC9' in text and 'MCP-7f3df4435e40430b832e8d5ff2137718' in text
    assert re.search(r'exit(?: status:)? 0', text, re.I), name
    rows = []
    for match in block_pattern.finditer(text):
        lo, hi, total, right, index, h, left, visits, h_hits, lifted, valid = match.groups()
        assert int(total) == TOTAL_RIGHT
        rows.append(segment(lo, hi, right, index, h, left, visits, h_hits, lifted, valid,
                            match.group(), 'AUTHOR_REPORT_TERMINAL_EXCERPT'))
    if n == 1:
        match = re.search(r'Right (\d+) bases,(\d+) carry index entries,(\d+) distinct h\. Left (\d+) bases,(\d+) visits,(\d+) h hits,(\d+) lifted-key candidate entries,(\d+) legal/full matches\.', text)
        assert match
        right, index, h, left, visits, h_hits, lifted, valid = match.groups()
        rows = [segment(0, 100000, right, index, h, left, visits, h_hits, lifted, valid,
                        match.group(), 'AUTHOR_REPORT_PROSE_COUNTERS')]
    elif n in (2, 3):
        bounds = re.search(r'Right ranks \[(\d+),(\d+)\)', text)
        match = re.search(r'RIGHT (\d+) INDEX (\d+) H (\d+)\nLEFT (\d+) VISITS (\d+) H_HITS (\d+) LIFTED_KEY_HITS (\d+) VALID (\d+)\nCOMPLETE', text)
        assert bounds and match
        right, index, h, left, visits, h_hits, lifted, valid = match.groups()
        rows = [segment(*bounds.groups(), right, index, h, left, visits, h_hits, lifted, valid,
                        bounds.group() + '\n' + match.group(), 'AUTHOR_REPORT_BOUND_AND_TERMINAL_EXCERPT')]
    elif n == 4:
        assert 'All three COMPLETE, process exit 0, each left visits 346979387' in text
        for line in text.splitlines():
            if not line.startswith('| ['):
                continue
            cells = [cell.strip() for cell in line.strip('|').split('|')]
            bounds = re.fullmatch(r'\[(\d+),(\d+)\)', cells[0])
            assert bounds
            right, index, h, h_hits, lifted, valid = cells[2:8]
            row = segment(*bounds.groups(), right, index, h, LEFT, VISITS, h_hits, lifted, valid,
                          line, 'AUTHOR_REPORT_COUNTER_TABLE')
            row['reported_method'] = cells[1]
            rows.append(row)
    assert rows, name
    source_id = f'F{n:02d}'
    for row in rows:
        row.update(source_id=source_id, source_filename=name,
                   source_immutable_url=observed['html_url'],
                   historical_execution_status='AUTHOR_REPORTED_COMPLETED_EXECUTION')
        if n == 19 and row['right_rank_start'] == 642100000:
            row['historical_execution_status'] = 'AUTHOR_RECOVERED_PRIOR_COMPLETED_EXECUTION_JOIN_NOT_RERUN'
        intervals.append(row)
    cumulative_matches = re.findall(r'(?:combined(?: right ranks| prior coverage)?|cumulative(?: exact coverage| author-executed| right)?|total) \[0,(\d+)\)', text, re.I)
    if n == 1:
        assert 'Right Q8 canonical preorder base ranks [0,100000)' in text
        cumulative_matches = ['100000']
    assert cumulative_matches, name
    claimed_cumulative = max(map(int, cumulative_matches))
    assert claimed_cumulative == max(row['right_rank_end_exclusive'] for row in rows), name
    report = {
        'source_id': source_id, 'filename': name, 'repository_path': observed['path'],
        'immutable_url': observed['html_url'], 'git_blob_sha1': git_blob(data),
        'sha256': sha256(data), 'size_bytes': len(data),
        'retrieval': ('LOCAL_FILE_REUSED_AND_VERIFIED_AGAINST_PINNED_DIRECTORY_BLOB'
                      if n in (19, 20) else 'FULL_GITHUB_FETCH_FILE_AT_PINNED_COMMIT'),
        'source_bytes_verified': True, 'author_researcher_id_reported': 'EM-DIRECT-D03BC9',
        'author_session_id_reported': 'MCP-7f3df4435e40430b832e8d5ff2137718',
        'author_activity_id_reported': 'RA-A468735D7C934B25C4B9614F',
        'author_scientific_status': 'UNREVIEWED / NOT_ADMITTED',
        'current_live_identity_inferred': False,
        'reported_cumulative_end': claimed_cumulative,
        'credited_intervals': [[r['right_rank_start'], r['right_rank_end_exclusive']] for r in rows],
        'reported_verification_lines': [line for line in text.splitlines()
            if re.search(r'independent.*(?:DP|mass|preorder)|packing.*(?:3456|3,456)|coordinate-boundary', line, re.I)],
        'reported_hash_and_archive_lines': [line for line in text.splitlines()
            if re.search(r'SHA256|raw stdout|original.*stdout|remote.*(?:archive|mirror)|reconstruct', line, re.I)],
    }
    reports.append(report)

intervals.sort(key=lambda row: row['right_rank_start'])
gaps, overlaps = [], []
cursor = 0
for row in intervals:
    lo, hi = row['right_rank_start'], row['right_rank_end_exclusive']
    if lo > cursor:
        gaps.append([cursor, lo])
    elif lo < cursor:
        overlaps.append([lo, min(cursor, hi)])
    cursor = max(cursor, hi)
assert len(intervals) == 24 and cursor == 762100000 and not gaps and not overlaps
assert sum(row['reported_right_count'] for row in intervals) == cursor

dedup = [
    {'source_id': 'F04', 'kind': 'COMPLETED_COMPARISON_DUPLICATE',
     'right_rank_interval': [70100000,71100000], 'additional_coverage': 0,
     'explanation': 'Packed and prior rank-carry comparison runs are byte-identical according to the author report; count this 1M interval once.'},
    {'source_id': 'F06', 'kind': 'INCOMPLETE_ATTEMPT',
     'right_rank_interval': [171100000,271100000], 'additional_coverage': 0,
     'explanation': '100M attempt timed out after RIGHT table output; no LEFT/COMPLETE or usable exclusion. Completed subslabs elsewhere supply actual credit.'},
    {'source_id': 'F03', 'kind': 'INCOMPLETE_COMPACT_LEFT_TABLE',
     'right_rank_interval': None, 'additional_coverage': 0,
     'explanation': 'Full left table generated, but timeout before INDEX and any right search. No right search coverage.'},
    {'source_id': 'F01', 'kind': 'OTHER_SPLIT_CORROBORATION',
     'right_rank_interval': None, 'additional_coverage': 0,
     'explanation': 'Q18(11,7) duplicate chunks [0,16) are not Q18(10,8) rank coverage.'},
    {'source_id': 'F19', 'kind': 'RECOVERED_PRIOR_EXECUTION',
     'right_rank_interval': [642100000,682100000], 'additional_coverage': 40000000,
     'explanation': 'Author recovered an actual prior completed run and reran only its verifier. Counts once in historical prefix, not as a newly executed join in this audit or the recovery step.'},
    {'source_id': None, 'kind': 'CUMULATIVE_OR_ROUND_SUMMARY', 'additional_coverage': 0,
     'explanation': 'Round totals (151M, 11M, 31M, 71M, paired 80M) and cumulative [0,X) claims are derived summaries, never additional intervals. Repeated complete left preprocessing is not extra right coverage.'},
]
limitations = [
    'This audit verifies the bytes of 20 immutable author reports and the internal consistency of their coverage chain; it does not rerun their joins.',
    'All sources remain author-level UNREVIEWED / NOT_ADMITTED; successful source retrieval and interval arithmetic do not create independent scientific review or admission.',
    'No standalone original stdout/resource/certificate files were acquired by this audit. Quoted terminal counters and claimed hashes are author report evidence, not independently rehashed original run artifacts.',
    'F05 references observed_1800.json and a reconstruction script with claimed byte-equality checks; those referenced files were not fetched or executed in this audit. No stdout was reconstructed or invented.',
    'Reported suffix-DP histogram and packing crosschecks do not constitute an independent full join execution.',
    'Historical author/SID/Activity values are preserved only as source provenance and do not establish the current live identity.',
    'Coverage is for the p13, v1, C2331 auxiliary exact integer model, fixed canonical rank order, and all 186722182 left bases; it does not by itself close native T6 obligations or other valuation layers.',
]
result = {
    'schema': 'T6_Q18_10_8_PREFIX_DOCUMENT_PROVENANCE_V1',
    'audit_kind': 'READ_ONLY_IMMUTABLE_AUTHOR_REPORT_COVERAGE_AUDIT',
    'repository': REPO, 'source_commit': COMMIT, 'source_directory': DIRECTORY,
    'directory_observation_url': f'https://api.github.com/repos/{REPO}/contents/{DIRECTORY}?ref={COMMIT}',
    'frozen_science_commit': SCIENCE,
    'model': {'p':13,'v':1,'C':2331,'Q_total':18,'Q_left':10,'Q_right':8,
              'all_left_base_ranks':[0,LEFT], 'total_right_base_ranks':TOTAL_RIGHT,
              'canonical_rank_order':'Source nondecreasing-atom preorder with parent emission at q=0'},
    'report_count': len(reports), 'fresh_full_fetch_count':18,'reused_blob_verified_count':2,
    'coverage': {'credited_interval_count':len(intervals),'union':[0,cursor],
                 'distinct_right_ranks':cursor,'gaps':gaps,'overlaps_after_dedup':overlaps,
                 'cumulative_claims_match_interval_endpoints':True,
                 'remaining_right_interval':[cursor,TOTAL_RIGHT],
                 'all_reported_valid_zero':True,
                 'sum_reported_lifted_key_entries':sum(r['reported_lifted_key_hits'] for r in intervals),
                 'sum_reported_carry_index_entries':sum(r['reported_carry_index_entries'] for r in intervals),
                 'join_execution_verified_in_this_audit':False},
    'reports':reports,'credited_intervals':intervals,'deduplication_and_noncoverage':dedup,
    'limitations':limitations,
}
json_bytes = (json.dumps(result,ensure_ascii=False,indent=2,sort_keys=True)+'\n').encode()
(ROOT/'prefix_provenance.json').write_bytes(json_bytes)

lines = [
 '# Q18(10,8) historical prefix: source report coverage audit', '',
 f'Source: `{REPO}@{COMMIT}`, `{DIRECTORY}`. Frozen science `{SCIENCE}`.', '',
 '**Result:** the 20 immutable author reports contain 24 distinct completed rank intervals whose union is exactly `[0,762100000)`. There is no gap or overlapping credited interval. Every interval reports zero valid matches against all 186,722,182 Q10 left bases. The complete Q8 rank domain has 1,615,733,203 entries; the suffix begins at 762,100,000.', '',
 '**Evidence level:** author report chain, `UNREVIEWED / NOT_ADMITTED`. This audit fetched 18 full reports and reused 2 existing full reports; all 20 bytestrings match the pinned directory Git blob and size. It did not rerun the joins or acquire the original standalone stdout files. Reported histogram/packing checks do not confer independent full-join replication.', '',
 '## Credited intervals', '',
 'All intervals are half-open. `VALID = 0`, `COMPLETE`, and exit 0 are reported for every row. `KEY hits` are expanded index-entry hits, not unique pairs.', '',
 '| # | RIGHT ranks | Count | KEY hits | Source |',
 '|---:|---|---:|---:|---|',
]
for i,row in enumerate(intervals,1):
    label = row['source_id']
    if row['historical_execution_status'].startswith('AUTHOR_RECOVERED'):
        label += ' recovered'
    lines.append(f"| {i} | `[{row['right_rank_start']},{row['right_rank_end_exclusive']})` | {row['reported_right_count']:,} | {row['reported_lifted_key_hits']:,} | [{label}]({row['source_immutable_url']}) |")
lines += ['', '## Deduplication and exclusions', '',
 '- The 1M interval `[70100000,71100000)` was reported under both packed and baseline implementations; it contributes only 1M distinct ranks.',
 '- The 100M attempt `[171100000,271100000)` timed out after RIGHT table construction and earns zero exclusion credit. Later completed subslabs supply the actual coverage.',
 '- The unfinished compact-left-table trial earns no right-rank coverage. The Q18(11,7) duplicate mentioned in F01 belongs to another split.',
 '- F19 recovers a prior completed `[642100000,682100000)` join and reports a new `[682100000,722100000)` join. The recovered 40M counts once as historical coverage, not a new join performed by this audit or at recovery.',
 '- Paired 80M, round 151M/11M/31M/71M, and cumulative `[0,X)` summaries are not additional intervals. F10’s conditional predecessor statement is supported by the preceding disjoint interval chain checked here.', '',
 '## Source and evidence limits', '',
 'All reports identify historical author `EM-DIRECT-D03BC9`, SID `MCP-7f3df4435e40430b832e8d5ff2137718`, Activity `RA-A468735D7C934B25C4B9614F`. These values do not resolve the current live session. The rank order and exact integer model are held fixed throughout the chain.', '',
 'The reports preserve actual-counter excerpts/tables or prose plus claimed stdout/verifier/resource hashes. Most say original raw files were retained in local archives and do not assert a remote archive mirror. F05 additionally references `observed_1800.json` and a lossless reconstruction script; neither was fetched or run by this audit. No original stdout has been manufactured from these reports.', '',
 'The accompanying `prefix_provenance.json` contains each report’s exact repository path, immutable URL, Git blob, SHA256, byte size, reported validation excerpts, credited intervals, and exclusions. All 20 source Markdown files are preserved unchanged in this directory.', '',
 f'Provenance JSON SHA256: `{sha256(json_bytes)}`.', '',
 'This closes the documentation continuity check for the historical prefix only. It does not promote the finite result to independent review or close other T6/native obligations.',
]
(ROOT/'PREFIX_COVERAGE.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(json.dumps({'reports':len(reports),'intervals':len(intervals),'coverage':result['coverage'],
                  'provenance_sha256':sha256(json_bytes),'source_files_all_blob_verified':True},indent=2))
