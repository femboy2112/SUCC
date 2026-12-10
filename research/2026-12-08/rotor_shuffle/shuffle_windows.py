"""Exact finite fixtures for the two #761 paths, their future windows and controls."""
from fractions import Fraction as F
from pathlib import Path
import json
import sys

# Permit explicit fixture checkout for standalone development as well as the repository layout.
packet = Path(__file__).resolve().parent
parent = packet.parent / "opposed_green_reflection"
if not parent.is_dir():
    parent = Path.cwd() / "research/2026-12-08/opposed_green_reflection"
sys.path.insert(0, str(parent))
from diagonal_drift import convergents


def discrepancy(value, start, length, q=16):
    point = (q**start * value) % 1
    points = []
    for _ in range(length):
        points.append(point)
        point = q*point % 1
    points.sort()
    return max(max(F(j+1,length)-t, t-F(j,length)) for j,t in enumerate(points))


def source_rows():
    sizes = (17, 37, 73, 131)
    end = 2*max(sizes)
    p = convergents(end+1)
    y = [v*16**k for k,v in enumerate(p)]
    innovation = [y[k+1]-16*y[k] for k in range(end)]
    x = [y[k+1]-y[k] for k in range(end)]
    # The irrational coefficient cancels in the exact identity for either formal choice b.
    for b in (F(0), F(7,19)):
        drift = [16**k*b/15-v for k,v in enumerate(y)]
        for k in range(1,end):
            assert 16*x[k] == 16**(k+1)*b-16*(drift[k+1]-drift[k])
            assert 16*x[k]+10*innovation[k] == 16**(k+1)*b+176*drift[k]-26*drift[k+1]
    rows = []
    for size in sizes:
        for start, length in ((0,4), (0,8), (2,8)):
            floors = [0,0,0]
            for k in range(size,2*size):
                ordinary = 16*x[k]
                for j,v in enumerate((ordinary,ordinary+10*innovation[k],10*innovation[k])):
                    floors[j] += int(discrepancy(v,start,length)*10**6)
            # Summing individual floors costs <1 unit; the second rounding costs <1 more.
            lower = [total//size for total in floors]
            rows.append({"B":size,"start":start,"length":length,
                         "mean_star_micro_lower_ordinary_shuffled_locked_shuffle":lower,
                         "common_interval_width_micro":2})
    return rows


def bernoulli(t):
    t %= 1
    return t*t-t+F(1,6)


def controls():
    # Finite rational common submeasure and exact continuous grid-vs-Haar energy.
    grid_rows = []
    for grid_size in (3,5,7,17,31):
        energy = sum(bernoulli(F(j,grid_size)) for j in range(grid_size))/grid_size
        assert energy == F(1,6*grid_size**2)
        # Replace innovation Haar by a containing finite grid only for the TV calibration.
        large = 19*grid_size
        theta = F(2,5)
        mixed = {k: F(1,large)*theta for k in range(large)}
        for j in range(grid_size):
            mixed[19*j] += (1-theta)/grid_size
        uniform = F(1,large)
        variation = sum(abs(w-uniform) for w in mixed.values())/2
        assert variation == (1-theta)*(1-F(1,19))
        grid_rows.append([grid_size, str(energy), str(variation)])
    # The model uses ν_i=p(i)δ_0+(1-p(i))G_17, p=(1+cos(2π*10*16^j*i))/2.
    # Laurent coefficients of g_h are exact; no sampling/integration of circular phases.
    late_peaks = []
    for rung in (0,1,3,8):
        frequency = 10*16**rung
        moments = []
        for s in range(10):
            h = 16**s
            spectrum = {0:F(1)} if h%17==0 else {0:F(1,2),frequency:F(1,4),-frequency:F(1,4)}
            moments.append(spectrum.get(-10*h,F(0)))
        assert moments[rung] == F(1,4) and moments.count(F(0))==9
        late_peaks.append([rung,str(moments[rung])])
    # A full grid with radix-fixed zero, and a locked seed that never passes the early test.
    assert discrepancy(F(0),0,8)==1
    assert discrepancy(F(1,15),3,8)==F(14,15)
    return {"columns_grid_size_grid_energy_finite_TV":grid_rows, "one_shuffled_rung":late_peaks}


def main():
    print(json.dumps({"formal_drift_identities":2*2*(2*131-1),
                      "finite_windows":source_rows(),"controls":controls()},indent=2))


if __name__ == "__main__":
    main()
