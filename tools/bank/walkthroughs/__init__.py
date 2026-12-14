"""Genius Academy walkthroughs for past problems, keyed by bank record id."""
from .aime_2025 import W as _aime_2025
from .aime_2024 import W as _aime_2024
from .problems_aime import P as _p_aime

WALKTHROUGHS = {**_aime_2025, **_aime_2024}

# Our own restatements of past problems, keyed by record id.
PROBLEMS = {**_p_aime}
