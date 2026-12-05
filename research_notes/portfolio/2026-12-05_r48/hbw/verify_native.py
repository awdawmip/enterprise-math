"""Run the frozen typed six-axis BRC compiler and compare its exact first-hit law."""
from argparse import ArgumentParser
from fractions import Fraction as F
from hashlib import sha1
import json
from pathlib import Path
import sys
from verify import kernel, coefficients, reduced, horner

HERE = Path(__file__).resolve().parent
SOURCE_BLOBS = {
    'brc_control_port.py':'44def6b8ac787e798d3cc2c6be16f873f91b9db8',
    'brc_transport.py':'be1debe367263931bd5e93fd750be3ed54624fe1',
    'brc_weighted_recurrent.py':'4e6b3132580e3cd70a20a0d8bd4d28792b961afb',
    'heartbeat_carry_peak.py':'44bde8bbff397adf8aec80fcb2bffa79c6e272e9',
    'heartbeat_peak_quotient.py':'db00aaf3be5640b966267a529124556ff713807e',
    'heartbeat_switching_carry.py':'81fa56ea5967daa9fbbec66f06fed696a5620bb5',
}
WL_TEST = 'research_notes/heartbeat_weighted_lift_20260927_AD0416/snapshot/tests/test_heartbeat_weighted_germ_lift.py'


def blob(path):
    data = path.read_bytes()
    return sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()


def run(source):
    src = source/'src'
    for name, expected in SOURCE_BLOBS.items():
        assert blob(src/'enterprise_math'/name) == expected
    assert blob(source/WL_TEST) == 'f6f08a01488564a1e4aa850a41369199c7c18835'
    sys.path.insert(0,str(src))
    from enterprise_math.brc_control_port import ControlPacket
    from enterprise_math.brc_transport import Affine, eye, matrix, mm
    from enterprise_math.heartbeat_carry_peak import compile_carry_peak
    from enterprise_math.heartbeat_peak_quotient import peak_observation_chain, passage_law, passage_prefix

    def block(a):
        return matrix([[a[i%2][j%2] if i//2==j//2 else 0 for j in range(6)] for i in range(6)])

    out=[]
    for k,h in [(1,0),(1,1),(2,1),(1,2)]:
        R = k+h+2
        u,v = block(((2,0),(0,1))),block(((1,0),(0,2)))
        shear = block(((1,2**k),(0,1)))
        atoms=[(u,F(1,8)),(mm(u,shear),F(1,8)),(v,F(1,4))]
        edges=[(0,0,w,Affine(a,(0,)*6),1) for a,w in atoms]
        stop=Affine(eye(6),(0,)*6)
        packet=ControlPacket.from_edges(2,0,1,edges+[(0,1,F(1,2),stop,1),(1,1,1,stop,1)])
        rows,hits,start = kernel(k,h)
        S = len(rows)
        aut = compile_carry_peak(packet,2,R,initial_control=0,max_states=2*S+1)
        assert aut.complete and len(aut.states)==2*S
        chain = peak_observation_chain(packet,aut)
        assert chain.complete and chain.duration==1
        length = 2*S+1
        direct = coefficients(rows,hits,start,length)
        native = passage_prefix(chain,length)
        assert native==tuple(F(x,8**t) for t,x in enumerate(direct))
        n,d = reduced(rows,direct)
        outrow = {}
        for z in [F(1),F(1,2)]:
            law = passage_law(chain,z=z)
            expected = F(horner(n,8/z),horner(d,8/z))
            assert law.probability[chain.initial]==expected and law.useful_states==S
            outrow[str(z)]=str(expected)
        if (k,h)==(1,1):
            assert native[8]==F(57,131072)
        out.append(dict(k=k,h=h,R=R,initial_control=0,safe_active=S,
                        native_active_plus_stopped=len(aut.states),status=aut.status,
                        exact_prefix_last_index=length,exact_PGF=outrow))
    return out

if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('source',type=Path,help='enterprise-math source checkout with the frozen blobs')
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    rows=run(args.source)
    if args.check:
        assert json.loads((HERE/'native.json').read_text())==rows
        print('PASS four frozen typed BRC passage_law and passage_prefix executions')
    else:
        print(json.dumps(rows,indent=2))
