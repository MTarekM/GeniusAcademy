"""Genius Academy walkthroughs for past problems, keyed by bank record id."""
from .aime_2025 import W as _aime_2025
from .aime_2024 import W as _aime_2024

WALKTHROUGHS = {**_aime_2025, **_aime_2024}
