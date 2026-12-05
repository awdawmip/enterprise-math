"""Read immutable Simple Loop branch artifacts, independently hash and replay them."""
import base64
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

REPO='awdawmip/enterprise-math'
HEAD='65ba37837c4f3e82383a7b85af71e08ac7ea43d8'
TASK='RS-SIMPLE-LOOP-R4-MACRO-DEPTH-CLASSIFICATION'
PARENT='TP2-9AB05574C3CA5534CB39'
RR='RR-43098A66BEAEFCBC0F4B'
ER='ER-910BCC93ABCE0C7A8C9B'
SCRIPT='artifacts/simple_loop_r4_macro_depth/check_simple_loop_r4.py'

def api(path):
    return json.loads(subprocess.check_output(['gh','api',f'repos/{REPO}/'+path]))

def get(path,ref=HEAD):
    obj=api('contents/'+path+'?ref='+ref)
    b=base64.b64decode(obj['content'])
    blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
    assert obj['sha']==blob
    return b,dict(path=path,source=ref,git_blob_sha1=blob,sha256=hashlib.sha256(b).hexdigest(),bytes=len(b))

def verify(replay=True):
    result,r=get(f'research_result_records/{TASK}/{RR}.json')
    execution,e=get(f'research_execution_records/{TASK}/{ER}.json')
    rr=json.loads(result);er=json.loads(execution)
    assert rr['publication_id']==er['publication_id']==PARENT and rr['execution_record_id']==ER
    assert er['task_id']==rr['task_id']==TASK and rr['researcher_id']==er['researcher_id']=='EM-SLR4-CCE75F'
    assert rr['claim_id']==er['claim_id']=='chatgpt-slr4-20260828-1432'
    original=api('issues/comments/5449496603')
    event=json.loads(original['body'])
    assert original['user']['id']==30957095 and original['author_association']=='OWNER'
    assert (event['event'],event['publication_id'],event['claim_id'],event['result_id'])==('HANDOFF',PARENT,er['claim_id'],RR)
    pins=[];raw={}
    for m in rr['output_manifest']:
        p=m['path'];b,row=get(p)
        assert m['git_blob_sha1']=='sha1:'+row['git_blob_sha1'] and m['sha256']=='sha256:'+row['sha256']
        original,_=get(p,rr['owner_head']);assert original==b
        raw[p]=b;pins.append(row)
    assert len(pins)==3 and SCRIPT in raw
    report={'branch_commit':HEAD,'owner_head':rr['owner_head'],'result':r,'execution':e,'outputs':pins,
            'handoff':{'id':5449496603,'event':event['event'],'result_id':event['result_id'],'source_ref':event['source_ref']},
            'original_disposition':rr['hard_target_disposition'],'source_exposure_status':rr['source_exposure_status'],
            'independence_status':rr['independence_status']}
    if replay:
        with TemporaryDirectory() as t:
            root=Path(t)
            for p,b in raw.items():
                d=root/p;d.parent.mkdir(parents=True,exist_ok=True);d.write_bytes(b)
            out=subprocess.check_output([sys.executable,'-IB',str(root/SCRIPT)],text=True,cwd=root)
        assert 'PASS SIMPLE_LOOP_R4_BLOCKING_MOTIF_AND_MACRO_DEPTH_EXACTLY_REFUTED' in out
        report['replay_stdout']=out
    return report

if __name__=='__main__':
    print(json.dumps(verify(),ensure_ascii=False,indent=2))
