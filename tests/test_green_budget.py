"""CD-06/07 finite controls. Use direct digit runs, transcripts and ordered pairs."""
from fractions import Fraction as Q
from itertools import combinations, product
from unittest import TestCase

from scripts.chronological_debt import prefix_budget


def run_cost(count, mask):
    terms = []
    for clock in range(count):
        depth = 0
        while clock + depth + 1 in mask:
            depth += 1
        terms.append(Q(1, 16**depth))
    return Q(count-1, count**2) * sum(terms)


def transcript(seed, budget):
    """The next clock skips one position iff the most recent answer was zero."""
    position = 1
    history = []
    for _ in range(budget):
        digit = int(seed * 16**position) % 16
        history.append((position, digit))
        position += 1 if digit else 2
    return tuple(history)


def samples(points):
    for x, y in product(points, repeat=2):
        d = (x-y) % 1
        yield Q(1, 6) - d*(1-d)


class GreenBudget(TestCase):
    def test_exhaustive_small_masks(self):
        for n in range(1, 8):
            for m in range(10):
                best = min(run_cost(n, mask) for mask in combinations(range(1, 10), m))
                actual = prefix_budget(n, m)
                self.assertIsInstance(actual, Q)
                self.assertEqual(actual, best)
                self.assertEqual(actual, run_cost(n, range(1, m+1)))

    def test_budget_domain(self):
        self.assertEqual(prefix_budget(2, 4096), run_cost(2, range(1, 4097)))
        for n, m in ((0, 0), (-1, 2), (1, -1), (3, 4097), (True, 1),
                     (1, False), (2.0, 3), (4, Q(1))):
            with self.assertRaises(ValueError):
                prefix_budget(n, m)

    def test_adaptive_zero_transcript_has_a_rival(self):
        # A nonzero answer actually changes the next position.
        self.assertEqual(transcript(Q(1, 2), 2), ((1, 8), (2, 0)))
        self.assertEqual(transcript(Q(0), 2), ((1, 0), (3, 0)))
        for n, m in product(range(2, 8), (0, 1, 3, 8)):
            path = transcript(Q(0), m)
            seen = dict(path)
            free = set()
            for clock in range(n):
                j = clock + 1
                while j in seen:
                    j += 1
                free.add(j)
            largest = Q(0)
            for bits in product((0, 8), repeat=len(free)):
                seed = sum((Q(b, 16**j) for j, b in zip(sorted(free), bits)), Q())
                self.assertEqual(transcript(seed, m), path)
                phases = [(seed * 16**a) % 1 for a in range(n)]
                loss = Q(1, 6) - sum(samples(phases))/n**2
                largest = max(largest, loss)
            self.assertGreaterEqual(largest, Q(15, 128)*run_cost(n, seen))
            self.assertGreaterEqual(largest, Q(15, 128)*prefix_budget(n, m))

    def test_sample_moments_with_replacement(self):
        biased = False
        for x, n, width in product((Q(0), Q(1, 2), Q(1, 17), Q(7, 29)),
                                   (1, 2, 5, 9), (1, 2, 4)):
            full = [(x*16**i) % 1 for i in range(n)]
            scale = 16**width
            values = list(samples([Q(int(y*scale), scale) for y in full]))
            self.assertEqual(len(values), n*n)
            mean = sum(values)/len(values)
            bias = mean - sum(samples(full))/n**2
            variance = sum((v-mean)**2 for v in values)/len(values)
            biased |= bias != 0
            self.assertLessEqual(abs(bias), Q(2, scale))
            self.assertLessEqual(variance, Q(1, 64))
            if x == Q(1, 2) and n == 2:
                self.assertEqual(variance, Q(1, 64))
        self.assertTrue(biased)


class CoinEstimator(TestCase):
    def test_all_two_digit_coins_and_overflow(self):
        from scripts.chronological_debt import sample_energy
        # Seed 1/2, phases 1/2 and 0. Fix these indices and expose two
        # digits of each uniform point. Ties at depth two force fallback.
        hits = skipped = 0
        for u, v in product(range(256), repeat=2):
            coins = iter((0, 1, u//16, v//16, u % 16, v % 16))
            reads = []

            def digit(d):
                reads.append(d)
                return 8 if d == 1 else 0

            result = sample_energy(2, 4, digit, lambda n: next(coins))
            self.assertEqual(result.probes, len(reads))
            self.assertEqual(reads, [1, 2, 2, 3] if {u//16, v//16} & {0, 8} else [1, 2])
            tied = bool({u, v} & {0, 128})
            self.assertEqual(result.complete, not tied)
            event = not tied and ((0 < u < 128) != (0 < v < 128))
            self.assertEqual(result.value, Q(1, 6) - Q(event, 2))
            hits += event
            skipped += tied
        self.assertEqual(hits, 2*127**2)
        self.assertEqual(skipped, 256**2-254**2)

    def test_discarding_overflows_is_also_biased(self):
        from scripts.chronological_debt import sample_energy
        hits = complete = 0
        for a, b in product(range(2), repeat=2):
            for u, v in product(range(256), repeat=2):
                tape = iter((a, b, u//16, v//16, u % 16, v % 16))
                out = sample_energy(2, 4, lambda d: 8 if d == 1 else 0, lambda n: next(tape))
                complete += out.complete
                hits += out.value < 0
        total = 4 * 256**2
        self.assertEqual((hits, total-complete), (4 * 127**2, 3062))
        for denominator, excess in ((total, Q(255, 131072)), (complete, Q(509, 1036328))):
            self.assertEqual(Q(1, 6) - Q(hits, 2*denominator) - Q(1, 24), excess)

    def test_exact_budget_point_and_ties(self):
        from scripts.chronological_debt import sample_energy
        # 4 trials of equal, zero phases. Fresh nonzero leading coins.
        self.assertEqual(sample_energy(1, 16, lambda d: 0, lambda n: n-1),
                         (Q(1, 6), 8, True))
        for m in range(20):
            self.assertEqual(sample_energy(2, m, lambda d: 0, lambda n: 0),
                             (Q(1, 6), 2*(m//2) if m >= 4 else 0, False))
        for bad in (-1, True, 16, 1.0):
            with self.assertRaises(ValueError):
                sample_energy(2, 4, lambda d: bad, lambda n: 0)
            with self.assertRaises(ValueError):
                sample_energy(2, 4, lambda d: 0, lambda n: bad)

    def test_two_prior_mean_and_sensitivity(self):
        # Small direct checks of the inequalities used before the large-N
        # risk bound. Enumerate all seeds and use direct ordered pairs.
        for n in range(2, 8):
            energies = {}
            for bits in product((0, 1), repeat=n):
                x = sum(Q(8*b, 16**(i+1)) for i, b in enumerate(bits))
                phases = [(x*16**i) % 1 for i in range(n)]
                energies[bits] = sum(samples(phases))/n**2
            for bits, energy in energies.items():
                for d in range(n):
                    other = bits[:d] + (1-bits[d],) + bits[d+1:]
                    self.assertLessEqual(abs(energy-energies[other]), Q(16, 15*n))

            def mean(t):
                return sum(t**sum(b)*(1-t)**(n-sum(b))*v for b, v in energies.items())

            for h in (Q(1, 16), Q(1, 128)):
                self.assertGreaterEqual(mean(Q(1, 8))-mean(Q(1, 8)+h), h/16)
