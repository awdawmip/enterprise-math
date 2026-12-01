"""Finite interval Fourier evaluation of the fixed round-13 smoothing kernel.

The original finite-box certificate supplies prime/nonprime labels; its generator
is never imported or run. mpmath.iv encloses each new elementary evaluation.
The analytic Fourier and centered-tail errors are paid separately.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import time

import mpmath
from mpmath import iv

ROOT = Path(__file__).resolve().parent
DEFAULT_OLD = ROOT / "fixed_input_excerpt.json"
SOURCE_SHA256 = "87d38c90799138bc35758b635d7e3c0e69452e7f956ce7881a2a8d7edb0ab5cd"


def dyadic(t):
    sign, man, exp, _ = t
    n = -man if sign else man
    return Q(n * (1 << exp), 1) if exp >= 0 else Q(n, 1 << -exp)


def bounds(x):
    return tuple(dyadic(t) for t in x._mpi_)


def rat(x):
    x = Q(x)
    return iv.mpf(x.numerator) / x.denominator


def hull(lo, hi):
    return iv.mpf([rat(lo).a, rat(hi).b])


def outward(x, digits=30):
    lo, hi = bounds(x)
    scale = 10**digits
    l = (lo.numerator * scale) // lo.denominator
    h = -((-hi.numerator * scale) // hi.denominator)
    def dec(n):
        sign = "-" if n < 0 else ""
        n = abs(n)
        return sign + str(n // scale) + "." + str(n % scale).zfill(digits)
    return {"lower": dec(l), "upper": dec(h),
            "integer_bounds": [str(l), str(h)], "denominator_power_of_10": digits,
            "internal_width_upper": str(hi-lo)}


def cadd(a, b):
    return a[0]+b[0], a[1]+b[1]


def cmul(a, b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def cscale(a, s):
    return a[0]*s, a[1]*s


def cdiv(a, b):
    d = b[0]*b[0]+b[1]*b[1]
    return (a[0]*b[0]+a[1]*b[1])/d, (a[1]*b[0]-a[0]*b[1])/d


def cis(t):
    return iv.cos(t), iv.sin(t)


def ceil_cuberoot(n):
    lo, hi = 0, 1
    while hi**3 < n:
        hi *= 2
    while hi-lo > 1:
        mid = (lo+hi)//2
        if mid**3 >= n:
            hi = mid
        else:
            lo = mid
    return hi


def load_old(path):
    raw = path.read_bytes()
    doc = json.loads(raw)
    if doc["schema"] == "EM_FOURIER_INPUT_EXCERPT_V1":
        provenance = doc["provenance"]
        assert provenance["sha256"] == SOURCE_SHA256
        flags = {int(n):flag for n,flag in doc["prime_labels"]}
        assert all(isinstance(v,bool) for v in flags.values())
        samples = {(r["J"],r["x"]):r for r in doc["samples"]}
        return flags,samples,provenance
    assert doc["schema"] == "em-positive-multiplicative-boxes-certificate-v1", doc["schema"]
    assert hashlib.sha256(raw).hexdigest() == SOURCE_SHA256
    flags = {}
    for row in doc["source_pulses"]:
        n, flag = row["n"], row["is_prime"]
        assert n not in flags or flags[n] == flag
        flags[n] = flag
    samples = {(r["J"], r["x"]): r for r in doc["samples"]}
    return flags, samples, {
        "source_commit": "ec2e0c96394c64da59b11fcbb7f622711ab4aed4",
        "source_path": "research_notes/portable_direct/rh_positive_smoothing_polylog_observations_20261130_e7559a/finite_smoothing/finite_smoothing_certificate.json",
        "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest(),
        "git_blob_sha1": hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest(),
        "distinct_labels_reused": len(flags),
    }


def moments(X, M, flags):
    zero = iv.mpf(0)
    A = [(zero, zero) for _ in range(M+1)]
    B = zero
    logX = iv.log(X)
    for n in range(X, 11*X+1):
        assert n in flags, ("missing reused primality label", n)
        logn = iv.log(n)
        b = 1-logn if flags[n] else iv.mpf(1)
        B += abs(b)
        angle = (iv.pi/2)*(logn-logX)
        for m in range(M+1):
            # Direct phases avoid exponential rectangle wrapping from a long
            # interval recurrence on the unit circle.
            power = (iv.mpf(1),zero) if m == 0 else cis(m*angle)
            A[m] = cadd(A[m], cscale(power, b))
    return A, B


def coefficients(M, J, centered_infinite_tail=True):
    h = [iv.log1p(iv.mpf(1)/(4*j*(j+1))) for j in range(1, J+1)]
    S = iv.log(4/iv.pi) if centered_infinite_tail else sum(h, iv.mpf(0))
    log2 = iv.log(2)
    out = [(log2/4, iv.mpf(0))]
    for m in range(1, M+1):
        omega = iv.pi*m/2
        z = cis(-omega*log2)
        num = cmul((z[0]-1,z[1]), (z[0]-2,z[1]))
        den = cmul((iv.mpf(0),-omega), (iv.mpf(-1),-omega))
        K = cdiv(num, den)
        factor = iv.mpf(1)
        for hj in h:
            a = omega*hj/2
            factor *= iv.sin(a)/a
        out.append(cscale(cmul(K,cis(-omega*S/2)),factor/4))
    return out


def evaluate(X, x, A, C):
    angle = -(iv.pi/2)*iv.log(rat(Q(x,X)))
    ans = C[0][0]*A[0][0]
    for m in range(1,len(C)):
        power = cis(m*angle)
        ans += 2*cmul(cmul(C[m],A[m]),power)[0]
    return ans


def fourier_tail(M, q):
    # Sum of both tails using the first q boxes and |K(-iw)| <= 6/w^2.
    w1 = iv.pi/2
    ratio = (32*iv.mpf(q)**2)/(w1*M)
    return 3*ratio**q/(w1*w1*(q+1)*M)


def old_interval(item):
    v = item["F_J"]
    d = 10**v["denominator_power_of_10"]
    return tuple(Q(int(x),d) for x in v["integer_bounds"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source-certificate",type=Path,default=DEFAULT_OLD)
    ap.add_argument("--max-k",type=int,default=4)
    ap.add_argument("--dps",type=int,default=65)
    ap.add_argument("--output",type=Path,default=ROOT/"fourier_certificate.json")
    args = ap.parse_args()
    iv.dps = args.dps
    started = time.monotonic()
    flags, old_samples, provenance = load_old(args.source_certificate)
    result = {"schema":"EM_FINITE_FOURIER_SMOOTHING_V1","status":"RUNNING",
              "predecessor":provenance,"interval_runtime":{"name":"mpmath.iv","version":mpmath.__version__,"dps":args.dps},
              "source_policy":"Reuse old prime/nonprime labels; evaluate new logs and trigonometric functions; no old generator or new sieve.",
              "windows":[],"finite_box_crosschecks":[],"counts":{"source_terms":0,"source_moment_updates":0,"coefficient_sinc_factors":0,"observations":0,"new_prime_sieves":0,"subset_terms":0,"tail_gauss_parameters":0}}
    for k in range(1,args.max_k+1):
        X=2**k; q=k+2; M=64*q*q; J=max(q,ceil_cuberoot(X))
        A,B=moments(X,M,flags)
        C=coefficients(M,J,True)
        tail=fourier_tail(M,q)
        mean=iv.mpf(1)/(288*iv.log(iv.mpf(9)/8)*J**3)
        eps=mean+tail
        assert bounds(eps)[1] < Q(9,256*X)
        fee=B*eps
        assert bounds(fee)[1] < bounds(iv.mpf(3)/8*iv.log(11*X))[0]
        xs=sorted({X,3*X//2,2*X})
        rows=[]
        for x in xs:
            approx=evaluate(X,x,A,C)
            assert bounds(approx)[1]-bounds(approx)[0] < Q(1,10**35)
            full=approx+hull(-bounds(fee)[1],bounds(fee)[1])
            rows.append({"x":x,"finite_fourier":outward(approx),"F_infinite_enclosure":outward(full),"strictly_positive":bounds(full)[0]>0})
        result["windows"].append({"k":k,"X":X,"q":q,"M":M,"J":J,"source_range":[X,11*X],
                                   "source_absolute_mass_upper":str(bounds(B)[1]),"centered_tail_kernel_fee_upper":str(bounds(mean)[1]),
                                   "fourier_kernel_fee_upper":str(bounds(tail)[1]),"total_value_fee_upper":str(bounds(fee)[1]),"observations":rows})
        counts=result["counts"]
        counts["source_terms"]+=10*X+1
        counts["source_moment_updates"]+=(10*X+1)*(M+1)
        counts["coefficient_sinc_factors"]+=M*J
        counts["observations"]+=len(xs)
        # Check a genuinely different implementation: compare with previously
        # published two-formula finite-box intervals; do not regenerate them.
        if k in (1,args.max_k):
            for oldJ in range(1,5):
                oldC=coefficients(M,oldJ,False)
                oldfee=B*fourier_tail(M,oldJ)
                for x in (X,2*X):
                    old=old_interval(old_samples[(oldJ,x)])
                    approx=evaluate(X,x,A,oldC)
                    enclosure=approx+hull(-bounds(oldfee)[1],bounds(oldfee)[1])
                    lo,hi=bounds(enclosure)
                    assert lo<=old[0] and old[1]<=hi, (k,oldJ,x,"old interval not enclosed")
                    result["finite_box_crosschecks"].append({"X":X,"x":x,"J":oldJ,"M":M,"published_interval_contained":True,
                                                            "fourier_enclosure":outward(enclosure),"paid_fourier_value_fee_upper":str(bounds(oldfee)[1])})
                counts["coefficient_sinc_factors"]+=M*oldJ
        print(json.dumps({"finished_k":k,"X":X,"M":M,"J":J,"observations_positive":all(x["strictly_positive"] for x in rows)}),flush=True)
    result["status"]="PASS"
    result["counts"]["finite_box_crosschecks"]=len(result["finite_box_crosschecks"])
    result["counts"]["all_infinite_enclosures_positive"]=all(r["strictly_positive"] for w in result["windows"] for r in w["observations"])
    result["elapsed_seconds"]=round(time.monotonic()-started,3)
    result["limits"]=["Finite computational checks; the unbounded theorem is the accompanying proof.","The infinity-tail fee is analytic, not a computed infinity-tail sample.","The full integer source scan costs O(X); this is not polylogarithmic total arithmetic.","Crosschecks reuse the exact older certificate and do not provide independent review."]
    args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({"status":"PASS","counts":result["counts"],"seconds":result["elapsed_seconds"]}),flush=True)


if __name__ == "__main__":
    main()
