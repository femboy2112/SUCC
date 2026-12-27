"""Localize the existing operational path category. See docs/ascensio/README.md.

The discrete groupoid can have infinitely many arrows even at finite horizon.
Reduction is an observation of the raw tape. It is never an execution check.
"""
from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from typing import Mapping

from .marked_affine import Affine23
from .operational_yoneda_descent import ObservationPathCategory
from .yoneda import Arrow


@dataclass(frozen=True)
class Zigzag:
    """Raw signed edge tokens, scoped to one path category instance and epoch."""

    chart: ObservationPathCategory
    epoch: int
    source: int
    letters: tuple[int, ...] = ()

    def __post_init__(self):
        if (not isinstance(self.chart, ObservationPathCategory)
                or type(self.epoch) is not int or self.epoch < 0
                or type(self.source) is not int or self.source not in self.chart.objects
                or type(self.letters) is not tuple
                or any(type(k) is not int or k == 0 for k in self.letters)):
            raise ValueError("invalid marked path")
        self._walk()  # Validate even the edges that will cancel.

    def _walk(self) -> int:
        edges = {k: (a, b) for a, row in self.chart.edges.items() for k, b in row}
        at = self.source
        for k in self.letters:
            if abs(k) not in edges:
                raise ValueError("unregistered observation")
            a, b = edges[abs(k)]
            start, stop = (a, b) if k > 0 else (b, a)
            if at != start:
                raise ValueError("noncomposable edge")
            at = stop
        return at

    @property
    def target(self) -> int:
        return self._walk()

    @classmethod
    def include(cls, chart: ObservationPathCategory, epoch: int, arrow: Arrow) -> Zigzag:
        if not isinstance(arrow, Arrow) or type(arrow.target) is not int:
            raise ValueError("positive arrow required")
        path = cls(chart, epoch, arrow.source, arrow.word)
        if path.forward() != arrow:
            raise ValueError("forged endpoint")
        return path

    def forward(self) -> Arrow:
        """Return a permissible Arrow on this very tape. Evidence stays external."""
        if any(k < 0 for k in self.letters):
            raise ValueError("formal inverse in raw history")
        return Arrow(self.source, self.target, self.letters)

    def then(self, later: Zigzag) -> Zigzag:
        if (self.chart is not later.chart or self.epoch != later.epoch
                or self.target != later.source):
            raise ValueError("context, epoch or endpoint mismatch")
        return Zigzag(self.chart, self.epoch, self.source, self.letters + later.letters)

    def converse(self) -> Zigzag:
        return Zigzag(self.chart, self.epoch, self.target,
                      tuple(-k for k in reversed(self.letters)))

    def reduced(self) -> Zigzag:
        stack = []
        for token in self.letters:
            if stack and stack[-1] == -token:
                stack.pop()
            else:
                stack.append(token)
        return Zigzag(self.chart, self.epoch, self.source, tuple(stack))

    def affine(self, labels: Mapping[int, Affine23]) -> Affine23:
        """Extend a declared chart labeling to a functor into the one-object group."""
        if (any(type(k) is not int for k in labels)
                or labels.keys() != self.chart.edge_labels.keys()
                or any(not isinstance(v, Affine23) for v in labels.values())):
            raise ValueError("label every positive edge of this chart")
        result = Affine23()
        for k in self.letters:
            step = labels[abs(k)]
            result = result.then(step if k > 0 else step.inverse())
        return result


def natural(chart: ObservationPathCategory, left: Mapping[int, Affine23],
            right: Mapping[int, Affine23], components: Mapping[int, Affine23]) -> bool:
    """Naturality on generators suffices even for arbitrarily long zigzags."""
    if (any(type(k) is not int for k in components)
            or components.keys() != set(chart.objects)
            or any(not isinstance(v, Affine23) for v in components.values())):
        raise ValueError("one change of frame per object required")
    for labels in (left, right):
        Zigzag(chart, 0, 0).affine(labels)
    return all(left[k].then(components[b]) == components[a].then(right[k])
               for a, row in chart.edges.items() for k, b in row)


@dataclass(frozen=True)
class Lift:
    """Partial bijection (None for a missed event), plus an optimality witness."""
    image: tuple[int | None, ...]
    cut: frozenset[int]
    neighbors: frozenset[int]

    @property
    def deficit(self):
        return len(self.cut) - len(self.neighbors)


def best_lift(allowed: tuple[frozenset[int], ...]) -> Lift:
    """Maximum packing of declared lawful contacts between two copies of a window.

    Left indices denote requested events, right indices denote source witnesses.
    Distinct copies with equal reports still count separately. No contacts inferred.
    """
    n = len(allowed)
    if any(not isinstance(row, frozenset) or
           any(type(j) is not int or not 0 <= j < n for j in row) for row in allowed):
        raise ValueError("witness index outside marked window")
    match = [None] * n
    owner = [None] * n
    while True:
        # Search alternating paths from every request still uncovered.
        queue = deque(i for i in range(n) if match[i] is None)
        reached = set(queue)
        via = {}
        while queue:
            i = queue.popleft()
            for j in sorted(allowed[i]):
                if j in via:
                    continue
                via[j] = i
                if owner[j] is None:
                    while j is not None:
                        i = via[j]
                        owner[j] = i
                        j, match[i] = match[i], j
                    break
                if owner[j] not in reached:
                    reached.add(owner[j])
                    queue.append(owner[j])
            else:
                continue
            break
        else:
            return Lift(tuple(match), frozenset(reached), frozenset(via))
