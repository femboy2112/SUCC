# Gaussian's demon and the blind Rubik's cube

**Thought experiment proposed by Leah, 2026-12-24.** This is a durable
record of the original conceptual proposal; the subsequent formal
choices are not attributed to the author as unstated axioms.

An expert can solve every finite Rubik's cube in finite time. Gaussian's
demon chooses a randomly sized cube and maximally shuffles it. The
expert wears glasses that hide every row/column not yet touched; only
the parts of the front face currently available to the observer are
visible. The cube is square to the observer. Each action must choose
one row or column and a direction of quarter turn (+/- 90 degrees),
and must be expressed relative to the visible information: the visible
slice, one to its left/right, or a perpendicular slice specified by it.
At the beginning there is no visible coordinate reference. The demon
can choose the actual slice adversarially given the observer's intended
choice. The act of choosing moves the touched information out of view,
so the next report may again be blank. The demon continues until the
first visible information appears.

**Question:** Can the observer still solve the cube?

The mathematical concern is not speedcubing. It is whether embodied
causal interaction can construct the coordinate frame needed to
describe the problem, even if every initial observation is empty,
without erasing the history of invisible interactions.

Open conventions in the original experiment: exactly what is touched,
whether touch follows material or a spatial line, how persistent touch
is, what geometric alignment is discernible, whether direction can be
overridden, whether the carrier size is fixed or is allowed to grow,
and what adversarial discretion remains after the first visible report.
“Maximally shuffled” gives no specified probability law; the manuscript
quantifies over every legally reachable initial colouring, so no
randomness assumption is needed. A different convention is a
different game, not a silent theorem extension.

See [MANUSCRIPT.md](MANUSCRIPT.md) for the persistent-material
interpretation, proof, hostile variants and native SUCC comparison.
