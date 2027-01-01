"""Isolate the bare imports used by the #1138 sibling packets."""

from contextlib import contextmanager
import sys

# These are the Python file stems from the original #1138 packet trees.
_PACKET_MODULES = (
    "activation",
    "affine_signal",
    "bipolar",
    "closure",
    "exhaustion",
    "fibration",
    "gradation",
    "horologium",
    "navigation",
    "odometer",
    "path_integral",
    "probe",
    "regeneration",
    "rigidity",
    "staircase",
    "valence",
)


@contextmanager
def packet_imports(packet, *additional_modules):
    """Let archive paths resolve local and sibling files for one replay."""
    module_names = (*_PACKET_MODULES, *additional_modules)
    search_path = sys.path.copy()
    previous = {name: sys.modules.pop(name)
                for name in module_names if name in sys.modules}
    sys.path.insert(0, str(packet))
    try:
        yield
    finally:
        sys.path[:] = search_path
        for name in module_names:
            sys.modules.pop(name, None)
        sys.modules.update(previous)
