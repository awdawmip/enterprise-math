from replay import *
from rp15_fused.run import solve

def main():
    cb,rep,setup=build();cls,_=variant();results=[]
    post=DemandDriver(DemandFactory(16)).classical_postprocess
    for ci,case in enumerate(PLAN['benchmark_cases']):
        seed=PLAN['seed_base']+ci*10000
        t=time.perf_counter();ref,_=solve(case,'fused',cb,rep,seed);base_s=time.perf_counter()-t
        t=time.perf_counter();rng=Tape(seed);outs=[];perf=Counter()
        for _ in range(PLAN['max_outputs']):
            e=cls(make_program(tuple(case),cb),cb,rep,F(1,100),'carry');r=e.sample(rng,post,1);outs.append(r);perf.update(e.performance)
            if r['status']!='SURVIVED' or r['result']['postprocessing']['factors']:break
        success=r['status']=='SURVIVED' and bool(r['result']['postprocessing']['factors'])
        got=dict(seed=seed,success=success,outputs=outs,rng_requests=rng.requests,rng_state=rng.getstate());new_s=time.perf_counter()-t
        old=load(ROOT/f'rp15_fused/evidence/SOLVES_{case[0]}_r0_parent.json.gz')[0]['result']
        assert encode(got)==encode(ref)==old
        results.append(dict(case=case,seed=seed,outputs=len(outs),success=success,factors=r['result']['postprocessing']['factors'] if success else [],baseline_seconds=base_s,grouped_seconds=new_s,performance=dict(perf)))
    print(json.dumps(dict(status='PASS',cases=results,actual_bank_core_calls=setup['actual_core_calls'],total_core_calls=len(CALLS),full_result_RNG_history_and_frozen_parent_equal=True),indent=2))
if __name__=='__main__':main()
