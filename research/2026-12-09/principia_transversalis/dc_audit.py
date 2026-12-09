#!/usr/bin/env python3
"""Independent floating sanity checks of a separately audited exact certificate.

This script does not certify mpmath quadrature error. The theorem-facing
certificate is dc_certificate.py; this is a separate numerical bearing.
"""
import argparse
from fractions import Fraction as F
import hashlib
import importlib.util
import json
from pathlib import Path

import mpmath as mp


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--target',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    spec=importlib.util.spec_from_file_location('audited_dc',args.target)
    dc=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(dc)
    mp.mp.dps=100
    mpf=lambda x:mp.mpf(x.numerator)/x.denominator
    pi=dc.pi_interval()
    sine_cases=[]
    for k in range(-20,21):
        r=F(k,37)
        lower,upper=dc.sin_turn_interval(r,pi)
        point=mp.sin(2*mp.pi*mpf(r))
        assert mpf(lower)<=point<=mpf(upper)
        sine_cases.append({'r':str(r),'point':mp.nstr(point,55),
            'interval_width':str(upper-lower)})
    lo,hi,scale=dc.machin_fixedpoint(256)
    assert mp.mpf(lo)/scale <= mp.pi <= mp.mpf(hi)/scale
    rows=[]
    for B,name,points,delta in (
        (8,'constant',[0]*8,F(1,8)),
        (8,'alternating',[(j%2)*(dc.GRID//2) for j in range(8)],F(1,8)),
        (8,'spatial_grid',[j*dc.GRID//8 for j in range(8)],F(1,8)),
        (16,'quadratic_grid',[(j*j*dc.GRID//32)%dc.GRID for j in range(16)],F(1,8)),
    ):
        # Independently form the full B by B rational Gram matrix, retaining
        # both oriented entries rather than reusing the grouped lag sums.
        entries=[]
        for i,x in enumerate(points):
            for j,y in enumerate(points):
                r=F((y-x)%dc.GRID,dc.GRID)
                kernel=r*r-r+F(1,6)
                entries.append((i-j,mpf(kernel)))
        def density(theta):
            return mp.fsum(c*mp.cos(2*mp.pi*lag*theta) for lag,c in entries)/B
        q=mpf(delta)
        integral=mp.quad(density,[-q,-q/2,0,q/2,q])
        row=dc.near_dc(points,delta,F(0),pi)
        lower,upper=map(F,row['near_dc_grid_interval'])
        assert mpf(lower)<=integral<=mpf(upper)
        # Whole-circle integral is checked by direct numerical quadrature too.
        full=mp.quad(density,[mp.mpf(-1)/2,-q,0,q,mp.mpf(1)/2])
        assert abs(full-mp.mpf(1)/6) < mp.mpf('1e-75')
        rows.append({'B':B,'fixture':name,'delta':str(delta),
            'full_matrix_pairs':B*B,'floating_quadrature':mp.nstr(integral,65),
            'exact_certificate_interval':[str(lower),str(upper)],
            'floating_whole_circle':mp.nstr(full,65)})
    result={
        'status':'VERIFIED_FINITE_FLOATING_SANITY_CHECK',
        'target_sha256':hashlib.sha256(args.target.read_bytes()).hexdigest(),
        'mpmath_version':mp.__version__,'decimal_precision':mp.mp.dps,
        'sine_cases':sine_cases,'machin_256bit_contains_mpmath_pi':True,
        'quadrature_cases':rows,
        'scope':'No rigorous quadrature remainder is claimed. Exact certificate validity is assessed in dc_audit.md by direct derivation. No repository suite or CI run.',
    }
    args.out.mkdir(parents=True,exist_ok=True)
    (args.out/'dc_audit_receipt.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'sine_cases':len(sine_cases),'quadrature_cases':len(rows),
        'target_sha256':result['target_sha256'],'status':result['status']}))


if __name__=='__main__':
    main()
