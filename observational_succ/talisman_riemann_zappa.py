"""Marked causal horizon currents and the Riemann--Zappa lag/epoch spectrum.

The exact finite coefficient engine uses TO's low-bit filtration, not
high-digit prefixes. No selected infinite upper bound is implied by a test.
"""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F

from observational_succ.talisman_chronological import epoch, verify_tower, completed_intervals
from observational_succ.talisman_origin_rigidity import raw_word, word_aperture
from observational_succ.talisman_origin_transversality import historical_branch, radix_depth
from observational_succ.talisman_transcendence import conductor_tower


def frame_current(before, after, pairs):
    """Jointly witnessed pair comparisons; + merger, - revelation/split.

    Keys are occurrence IDs, not labels. The pair list is an explicit
    declared comparison domain, never a product of unrelated histories.
    """
    pairs = tuple(pairs)
    if before.keys() != after.keys() or len(set(pairs)) != len(pairs):
        raise ValueError("same marked domain and unique pairs required")
    if any(a == b or a not in before or b not in before for a, b in pairs):
        raise ValueError("unpaid or diagonal pair")
    return tuple((a, b, int(before[a] == before[b]),
                  int(after[a] == after[b]),
                  int(after[a] == after[b]) - int(before[a] == before[b]))
                 for a, b in pairs)


def first_split(a, b, depth):
    """Least 1-based low-bit separation, depth+1 for unresolved terminal pair."""
    if (type(depth) is not int or depth < 1
            or any(type(x) is not int or not 0 <= x < 2**depth for x in (a, b))):
        raise ValueError("finite word domain")
    x = a ^ b
    return (x & -x).bit_length() if x else depth+1


def shell_weight(cut, j, depth):
    """q_j I_j - q_(j-1) I_(j-1); zero after the first split."""
    if not 1 <= j <= depth or not 1 <= cut <= depth+1:
        raise ValueError("unpaid aperture cut")
    return 2**(j-1) * (1 if j < cut else -1 if j == cut else 0)


def determinant_cut(a, b):
    """Independent exact TO-2b cut directly from actual odd source remainders."""
    if a.M != b.M or a.D % 2 == 0 or b.D % 2 == 0:
        raise ValueError("common odd word chart required")
    d = 4*radix_depth(a.M)
    x = (b.D*a.remainder - a.D*b.remainder) % a.M
    return (x & -x).bit_length() if x else d+1


@dataclass(frozen=True)
class HorizonAtlas:
    start: int
    B: int
    L: int
    M: int
    H: int
    depth: int
    labels: tuple
    # Unordered forward pairs; the factor 2 below accounts for reversed orientation.
    pairs: tuple                  # absolute earlier, later, first split
    counts: tuple                 # counts[cut-1][lag], includes terminal survivors
    charges: tuple                # f_0,...,f_d
    signed: tuple                 # normalized net shell at each level
    variation: tuple              # normalized pairwise TV at each level
    all_terminal: F               # terminal ALL off-diagonal (not only long)
    variation_bound: F

    @property
    def mu(self):
        return self.charges[0]

    @property
    def terminal(self):
        return self.charges[-1]

    @property
    def total_variation(self):
        return sum(self.variation, F(0))

    @property
    def variation_floor(self):
        """Counting/Jensen floor; clips at zero but never subtracts carry."""
        return sum((max(F(0), 1-F((2* self.H+1)*2**j,self.L))
                    for j in range(self.depth)),F(0))

    @property
    def renormalized_excess(self):
        return self.total_variation-self.variation_floor

    def lag_shells(self):
        """Signed coefficients [depth-1][lag], exact, with no floating s input."""
        n = F(2, self.B*self.L)
        return tuple(tuple(n*sum(shell_weight(c, j, self.depth)*self.counts[c-1][h]
                                 for c in range(1, self.depth+2))
                           for h in range(self.L)) for j in range(1, self.depth+1))

    def lag_variation(self):
        n = F(2, self.B*self.L)
        return tuple(tuple(n*sum(abs(shell_weight(c, j, self.depth))*self.counts[c-1][h]
                                 for c in range(1, self.depth+2))
                           for h in range(self.L)) for j in range(1, self.depth+1))

    def lag_dirichlet(self, s=0, *, variation=False):
        """Evaluate at integer s exactly. General complex function is defined on paper."""
        if type(s) is not int:
            raise ValueError("exact integer evaluation only")
        rows = self.lag_variation() if variation else self.lag_shells()
        return sum((F(h)**(-s)*row[h] for row in rows for h in range(1, self.L)), F(0))


def horizon_atlas(labels, L, M, H, *, start=0):
    """All original eligible clocks, terminal readout and cuts retained."""
    labels = tuple(labels)
    B = len(labels)
    if any(type(x) is not int for x in (L,M,H,start)):
        raise ValueError("integer clock and aperture required")
    d = 4*radix_depth(M)
    if (not B or type(start) is not int or start < 0 or not 1 <= L <= B
            or B % L or not 0 <= H < L
            or any(type(w) is not int or not 0 <= w < M for w in labels)):
        raise ValueError("complete marked atlas required")
    counts = [[0]*L for _ in range(d+1)]
    marks = []
    all_matches = 0
    for c in range(0, B, L):
        freq = Counter(labels[c:c+L])
        all_matches += sum(v*(v-1) for v in freq.values())
        for a in range(c, c+L):
            for b in range(a+H+1, c+L):
                cut = first_split(labels[a], labels[b], d)
                counts[cut-1][b-a] += 1
                marks.append((start+a, start+b, cut))
    totals = tuple(map(sum, counts))
    norm = F(2, B*L)
    f = tuple(norm*2**j*sum(totals[j:]) for j in range(d+1))
    signed = tuple(b-a for a, b in zip(f, f[1:]))
    tv = f[:-1]    # exact because each alive dyadic pair has |shell|=q_(j-1)
    all_final = F(M*all_matches, B*L)
    bound = d*(f[-1] + F(M*(2*H+1), L))
    assert f[0] == F((L-H-1)*(L-H), L*L)
    assert all(x>=max(F(0),1-F(2**j*(2*H+1),L)) for j,x in enumerate(f))
    assert abs(f[-1]-f[0]) <= sum(tv, F(0)) <= bound
    assert all_final <= f[-1]+F(2*M*H,L)
    return HorizonAtlas(start,B,L,M,H,d,labels,tuple(marks),tuple(map(tuple,counts)),
                        f,signed,tv,all_final,bound)


@dataclass(frozen=True)
class NativeAtlas:
    tower: tuple                  # whole authenticated origin, including descendants
    words: tuple                  # full Q, R, D, scaled, actual clocks
    branches: tuple               # TO-1 selected inverse certificates
    completed: tuple              # actual full integer quotient, not only residue
    completion_intervals: tuple   # explicit interval guarantees
    tail: tuple
    raw: HorizonAtlas
    real: HorizonAtlas


def native_atlas(m, *, H=None, multiplier=1, tower=None):
    """Literal global dyadic atlas, same-source raw and certified completion.

    H defaults to h=log_16 M (an admissible fixed schedule). If the
    input tower is supplied every prefix row is verified, not trusted.
    """
    if type(m) is not int or type(multiplier) is not int:
        raise ValueError("integer atlas parameters required")
    B,L,K = epoch(m, multiplier)
    M = word_aperture(K)
    h = radix_depth(M)
    H = h if H is None else H
    if type(H) is not int or not h <= H < L:
        raise ValueError("unpaid native long-lag aperture")
    nmax = 2*B-1+h
    tower = conductor_tower(nmax) if tower is None else tuple(tower)
    if len(tower) <= nmax:
        raise ValueError("unpaid descendant")
    verify_tower(tower)
    words = tuple(raw_word(t.n,t.D,t.scaled,M) for t in tower[B:nmax+1])
    branches = []
    for i in range(B):
        # Construct the literal signed segment from the marked source emissions,
        # NOT from the difference of endpoints to be verified.
        a,b = words[i],words[i+h]
        segment = sum((16**(b.clock-n)*tower[n].increment*(b.D//tower[n].D)
                       for n in range(a.clock+1,b.clock+1)),0)
        branches.append(historical_branch(a,b,segment))
    intervals,tail = completed_intervals(tower,B,B)
    # Adaptive certification if one interval touches a word seam.
    extra = 10
    while True:
        quotients = tuple((lo*M//1, hi*M//1) for lo,hi in intervals)
        if all(a == b for a,b in quotients):
            break
        extra *= 2
        if extra > 160:
            raise ValueError("completion unresolved at finite precision budget")
        intervals,tail = completed_intervals(tower,B,B,extra=extra)
    comp = tuple(int(a) for a,b in quotients)
    words = words[:B]
    if any(q-w.quotient not in (0,1) for q,w in zip(comp,words)):
        raise ValueError("completion seam exceeds inherited one-word domain")
    raw = horizon_atlas((w.residue for w in words),L,M,H,start=B)
    real = horizon_atlas((q%M for q in comp),L,M,H,start=B)
    for a,b,cut in raw.pairs:
        assert determinant_cut(words[a-B],words[b-B]) == cut
    return NativeAtlas(tower,words,tuple(branches),comp,intervals,tail,raw,real)


def epoch_dirichlet(atlases, z=0, s=0, *, variation=False):
    """Exact finite two-variable sum at integer arguments (absolute dyadic clock)."""
    atlases = tuple(atlases)
    if type(z) is not int or type(s) is not int:
        raise ValueError("exact integer evaluation only")
    if any(a.start != a.B or a.B & (a.B-1) for a in atlases):
        raise ValueError("absolute dyadic epoch geometry required")
    if any(a.B >= b.B for a,b in zip(atlases,atlases[1:])):
        raise ValueError("ordered disjoint epochs only")
    return sum((F(a.B)**(-z)*a.lag_dirichlet(s,variation=variation)
                for a in atlases),F(0))
