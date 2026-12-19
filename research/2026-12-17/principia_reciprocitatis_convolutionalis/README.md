# Principia Reciprocitatis Convolutionalis

[Manuscript](MANUSCRIPT.md) · [Validation](VALIDATION.md) ·
[Exact receipt](receipt.json)

Shift the literal BBP–Collatz kernel to get
pi + log(5) - 2 atan(1/2) as the two-pole series.
Derive the exact autonomous second-order marked feedback,
free affine gap semigroup and paired 2/3-adic word cylinders.
The genuine path-gap-weighted radix-16 response has norm
1/4; its squared-gap null-centered channel has norm 25/36.
A typed path category supplies an actual natural
transformation and faithful full edge tape, with pi as
the successor boundary rather than the common orbit value.

The weighted response is not a Collatz descent theorem
or BBP digit cancellation theorem; exact feedback
identification is distinct from physical action selection.

Replay here:
    python -m unittest -v test_reciprocity
    python probe.py >/tmp/cr-replay.json
    cmp receipt.json /tmp/cr-replay.json
