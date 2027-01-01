"""Equations used to compare reconstruction methods before the production fit."""

from pathlib import Path

from lwc.combined import instrument as load

HERE = Path(__file__).parent / "baseline"


def instrument(side):
    return load(side, HERE)
