"""Regenerate short receipt; --full also repeats the exact 602^2 pair search."""
import argparse
import json
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[2]))
from observational_succ import quartic_coercivity as qc
from observational_succ.crossing_suffix import survivors
from observational_succ.cucc import actual_word, word_seed

def receipt():
    x=165
    rows=qc.lifted_history(x,17)
    bank,_=qc.balanced_bank(x)
    reports=qc.paid_gamma_roundtrip(bank,bank.epoch,tuple(r.state for r in rows),3)
    record=qc.recover_mark(x,27,17,bank,reports[-1])
    S=sorted(survivors())
    A=S[0]+S[0]
    mark=qc.expanded(A)
    m=3**24
    comp=qc.reverse_competitor(mark.carry*pow(2**38,-1,m)%m,24)
    start=word_seed(A)+2**80
    word,y=actual_word(start,24)
    assert word==A
    ancestor=qc.inverse_word(y,comp)
    banks=[]
    for x in (165,2**20+1,2**70+1,2**120+1):
        h=(qc.crossing_upper(x)-x)//2
        balanced,r=qc.balanced_bank(x)
        t,exact=qc.earliest_triad(x)
        s=qc.seven_bank(x)
        banks.append(dict(source=x,odd_capacity=h,balanced_powers=balanced.powers,
                          balanced_modulus=balanced.modulus,balanced_epoch=balanced.epoch,
                          exact_earliest_epoch=t,earliest_powers=exact.powers,
                          earliest_modulus=exact.modulus,seven_powers=s.powers,seven_epoch=s.epoch,
                          cube_root=r,large_epochs_symbolic=True))
    return dict(scope="exact finite controls and analytic birth arithmetic, not a termination proof",
                selected_control=dict(source=165,states=[r.state for r in rows],
                                      word=record.word,carry=record.carry,ticks=record.ticks,
                                      endpoint=record.state,altitude=str(record.altitude),
                                      tilt=str(record.tilt),bank=bank.powers,epoch=bank.epoch,
                                      earlier_descent=True,tilt_ceiling_fails=record.tilt>qc.R,
                                      recovered_endpoint_reports=reports[-1]),
                bank_budgets=banks,
                crossing_runs=[qc.crossing_run_bound(j) for j in range(5)],
                pair_witness=dict(pair=A,competitor=comp,start=start,target=y,
                                  competing_source=ancestor,smaller=ancestor<start),
                repeated_word_control=dict(source=3,word=[1],exact_repetitions=qc.repeat_debt(3,(1,))),
                pair_receipt="pair_receipt.json")

def serialized(data):return json.dumps(data,sort_keys=True,indent=2)+"\n"
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    parser.add_argument("--full",action="store_true")
    opt=parser.parse_args()
    short=serialized(receipt())
    files=[(HERE/"receipt.json",short)]
    if opt.full:files.append((HERE/"pair_receipt.json",serialized(qc.pair_table())))
    for path,data in files:
        if opt.write:path.write_text(data)
        elif path.read_text()!=data:raise SystemExit("receipt mismatch: "+str(path))
        print("PASS",path.name)
if __name__=="__main__":main()
