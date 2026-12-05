"""Recheck immutable R037 branch evidence and the R41 publication boundary."""
import base64
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
REPO = 'awdawmip/enterprise-math'
SOURCE = 'a6d8a0127ac77195ff0d9b79cbc9d5ed8da5e742'
TASK = 'RS-R037-R033-R034-INDEPENDENT-ALGORITHM-DATA-REPLICATION-AUDIT'
PUB = 'TP2-FEE5990D460CCB106345'
PARENT = 'LEGACY_CONTROL_CUTOVER_RS_R037_R033_R034_INDEPENDENT_ALGORITHM_DATA_REPLICATION_AUDIT'
BASE_812 = 'research_artifacts/R037_R033_R034_INDEPENDENT_REPLICATION/'
RUNNER_812 = 'scripts/check_r037_independent_replication.py'
TEST_812 = 'tests/test_r037_independent_replication.py'
RUNNER_522 = 'research/r037_independent_replication.py'
TOPO_518 = 'research/r033_generated/R033_TOPOLOGY_ATLAS.json'
HEADS = {812:'87d617a90d81b6197d521699512e1894db4346d8', 522:'744fcf737d1037cc1c1a3ba810ce79817fd4f464',
         518:'c2aa1758c6cf8f194d8b4493b90c903a2dfcd048', 1083:'3d82e5b461f54947021fc19341c9fc8d0a5d1390',
         1092:'70a76320f57e017cb71d1eeb7f828011361ded1d',1306:'fb580c4330408c05a6adc9a1ef7279ad1e38ef07'}

def api(path):
    return json.loads(subprocess.check_output(['gh','api',f'repos/{REPO}/'+path]))

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def unique(names,fragment):
    found = [p for p in names if fragment in p]
    assert len(found)==1, (fragment,found)
    return found[0]

def fetch_object(item):
    num,path = item
    commit = HEADS[num]
    obj = api('contents/'+path+'?ref='+commit)
    raw = base64.b64decode(obj['content'])
    git_blob = hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
    assert len(raw)==obj['size'] and git_blob==obj['sha'], path
    return (num,path), {'source':commit, 'path':path, 'git_blob_sha1':git_blob,
                        'sha256':digest(raw),'bytes':len(raw)},raw

def choose_paths():
    # Immutable paths are cached in the accompanying manifest after the original PR file-list check.
    frozen=HERE/'objects.json'
    if frozen.is_file():
        return [(int(num),r['path']) for num,rows in json.loads(frozen.read_bytes())['files_by_pr'].items() for r in rows]
    paths=[]
    for n in (812,522,518,1083,1092,1306):
        pr=api('pulls/'+str(n))
        assert pr['head']['sha']==HEADS[n], (n,pr['head']['sha'])
        files=[r['filename'] for r in api(f'pulls/{n}/files?per_page=100')]
        if n==522: files=[RUNNER_522,unique(files,'FULL_REPLICATION_MATRIX'),unique(files,'R033_REPLICATION_ATLAS')]
        if n==518: files=[TOPO_518]
        if n in (1083,1092): files=[unique(files,'research_execution_records/'),unique(files,'research_result_records/'),unique(files,'research_artifacts/')]
        paths.extend((n,p) for p in files)
    return paths

def execute_812(root,raw):
    for name in [RUNNER_812,TEST_812]:
        p=root/name
        p.parent.mkdir(parents=True,exist_ok=True); p.write_bytes(raw[812,name])
    output=subprocess.check_output([sys.executable,'-IB',str(root/RUNNER_812)],cwd=root)
    runner=json.loads(output)
    subprocess.run([sys.executable,'-IB','-c',
        "import runpy,sys; m=runpy.run_path(sys.argv[1]); names=sorted(k for k in m if k.startswith('test_')); assert len(names)==3; [m[k]() for k in names]",
        str(root/TEST_812)],cwd=root,check=True)
    rpt=json.loads(raw[812,BASE_812+'R034_REPLICATION_ATLAS.json'])['finite_path_counts']
    assert list(map(list,zip(rpt['support_fcc'],rpt['support_hcp'])))==runner['supports_n0_n12']
    assert rpt['return_both']==runner['return_counts_n0_n12'] and runner['status']=='PASS'
    matrix=json.loads(raw[812,BASE_812+'EVIDENCE_MATRIX.json'])
    assert len(matrix['claims'])==24 and matrix['summary']['strict_provenance_clean'] is False
    assert runner['distance_bfs_radius']==20 and runner['barlow_returns_equal_through_n']==12
    return {'runner':runner,'runner_stdout_sha256':digest(output),'focused_tests_passed':3,
            'evidence_rows':len(matrix['claims']),'original_evidence_summary':matrix['summary']}

def execute_522(root,raw):
    src=root/'parallel_topology.py';src.write_bytes(raw[522,RUNNER_522])
    code="""import runpy,json,sys
m=runpy.run_path(sys.argv[1]); ans={}
for kind in ('fcc','hcp'):
    ans[kind]={}
    for r in range(21):
        v=m['boundary_complex'](kind,r);f=12*(3*r*r+3*r+1)
        assert (v['V'],v['E'],v['F'],v['chi'])==(f+2,2*f,f,2)
        assert v['connected'] and v['edge_incidence']=={2:2*f} and v['vertex_links_cycles']
        ans[kind][r]=v
print(json.dumps(ans,sort_keys=True,separators=(',',':')))
"""
    output=subprocess.check_output([sys.executable,'-IB','-c',code,str(src)],cwd=root)
    res=json.loads(output)
    comparison=json.loads(raw[812,BASE_812+'R033_REPLICATION_ATLAS.json'])['boundary_complex_finite_certificate']
    for key,row in comparison['samples'].items():
        for world in res: assert all(res[world][key[1:]][k]==v for k,v in row.items())
    upstream=json.loads(raw[518,TOPO_518])
    for key,row in upstream['reference_samples'].items():
        for world in res:
            assert all(res[world][key[1:]][k]==v for k,v in row.items())
    return {'method':'R037 parallel author PR522 rational Voronoi face/edge/link checker',
            'rows':sum(len(rows) for rows in res.values()),'data':res,'canonical_output_sha256':digest(output),
            'pr812_f_vector_samples_crosschecked':list(comparison['samples']),
            'pr518_f_vector_samples_crosschecked':list(upstream['reference_samples']),
            'upstream_source_reported_all_radius_status':upstream['all_radius_status']}

def rejects_false_intake(mathematical,alleged):
    return alleged['researcher_id']==mathematical['researcher_id'] and alleged['return_path'].endswith(
        'R037_R033_R034_INDEPENDENT_ALGORITHM_DATA_REPLICATION_AUDIT_RETURN_20260828.md')

def main():
    paths=choose_paths()
    assert sum(n==812 for n,p in paths)==9
    with ThreadPoolExecutor(max_workers=4) as pool: got=list(pool.map(fetch_object,paths))
    raw={key:content for key,row,content in got}
    files={str(n):[row for (i,p),row,content in got if i==n] for n in HEADS}
    manifest={'repository':REPO,'source_cut':SOURCE,'files_by_pr':files}
    out=HERE/'objects.json'
    if out.exists(): assert json.loads(out.read_bytes())==manifest
    else: out.write_text(json.dumps(manifest,indent=2)+'\n')
    mat=json.loads(raw[812,BASE_812+'EVIDENCE_MATRIX.json'])
    rejected=[]
    for n in (1083,1092):
        rp=unique([p for i,p in paths if i==n],'research_result_records/')
        er=unique([p for i,p in paths if i==n],'research_execution_records/')
        s=json.loads(raw[n,rp]);e=json.loads(raw[n,er]);assert s['execution_record_id']==e['execution_record_id']
        assert s['task_id']==TASK and s['publication_id']==PUB and not rejects_false_intake(mat,s)
        rejected.append({'pr':n,'result':s['result_id'],'researcher_id':s['researcher_id'],'ER':e['execution_record_id'],'return_path':s['return_path']})
    assert not any('research_result_records/' in p or 'research_execution_records/' in p for n,p in paths if n in (812,1306))
    with TemporaryDirectory(prefix='r037-') as temp:
        root=Path(temp)
        with ThreadPoolExecutor(max_workers=2) as pool:
            a=pool.submit(execute_812,root,raw);b=pool.submit(execute_522,root,raw)
            run=a.result();top=b.result()
    report={'source':SOURCE,'task':TASK,'publication':PUB,'preservation_parent_label':PARENT,
            'PR812_original':run,'parallel_finite_topology':top,'rejected_as_PR812_results':rejected}
    path=HERE/'verification.json';bytes_=(json.dumps(report,indent=2)+'\n').encode()
    if path.exists(): assert path.read_bytes()==bytes_
    else: path.write_bytes(bytes_)
    print('PASS: 9 PR812 dual digests, 3 PR812 tests, 24 source claims, 42 parallel boundary complexes, both preservation substitutions rejected')

if __name__=='__main__':
    main()
