"""The Window: named distortions of an observation, and a measure of how much of the truth survives them (D-0015, D-0016)."""
from .measure import rank_correlation, survival_error, survival_width  # noqa: F401
from .operators import Blend, Blur, DistanceError, Extinction, LineOfSight, dot_test  # noqa: F401
