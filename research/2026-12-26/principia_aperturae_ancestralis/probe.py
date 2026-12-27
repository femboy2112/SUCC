"""Exact witnesses for the carried deep-phase theorem and frame-capacity adversaries."""
import json
from hashlib import sha256
from fractions import Fraction as F
import aperture as C
def default(x):
    if isinstance(x,F):return [x.numerator,x.denominator]
    raise TypeError(type(x))
def canon(x):return json.dumps(x,default=default,sort_keys=True,separators=(",",":"))
def digest(x):return sha256(canon(x).encode()).hexdigest()
def receipt():
    depths={p:2 for p in C.P};cutoffs={p:p for p in C.P}
    r=C.augmented_bank(32,96,depths,cutoffs)
    single=C.augmented_bank(16,96,{19:1},{19:19})
    controls=[]
    for B,A,k,clock,mode in ((160,32,4,24,"absolute"),(160,64,4,12,"circle"),
                              (512,256,4,12,"circle"),(160,80,4,12,"circle")):
        z=C.restart(B,A,k,clock,mode);z["frame"]=C.classify_restart(z)
        z["certified_nonzero_primitive_proxy"]=7*z["uniform_error"]<z["primitive_lower"]
        controls.append(z)
    x=C.DC.journal(24,4)
    return dict(actual_bank=dict(rows=len(r),full_digest=digest(r),
                      grid_receipt=C.finite_product_cells(r,depths,2,16**4)),
                single_grid=C.finite_product_cells(single,{19:1},2),
                literal_labels=[C.clock_label(r[-1]["augmented"][p],p,2,4,16**5) for p in C.P],
                prime_support=[C.prime_support(u) for u in (1,64,128,256,512)],
                frame_transport=C.frame_transport_check(24),
                absolute_boundary=[C.exact_boundary_identity(x,s,4,4) for s in range(21)],
                foreign=controls)
if __name__=="__main__":print(json.dumps(receipt(),default=default,sort_keys=True,indent=2))
