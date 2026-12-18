"""Deterministic allocation illustration on invented normalized P&L series."""

from itertools import product
import json
from math import isfinite
from statistics import correlation, variance


OBSERVATIONS = {
    "north": {1: .008, 2: -.004, 3: .012, 4: -.002, 5: .011, 6: -.007},
    "north_copy": {1: .004, 2: -.002, 3: .006, 4: -.001, 5: .0055, 6: -.0035},
    "east": {1: -.003, 2: .009, 3: -.001, 4: .010, 5: -.004, 6: .006},
    "west": {1: .006, 2: .004, 3: -.007, 4: .001, 5: .003, 6: .008},
    "sparse": {1: .012, 2: -.007},
}


def allocate(observations, cutoff):
    eligible = {}
    screened = {}
    for name, series in sorted(observations.items()):
        current = {day: value for day, value in series.items() if day <= cutoff}
        if len(current) < 4 or not all(isfinite(value) for value in current.values()):
            screened[name] = "insufficient or invalid observations"
        elif len(set(current.values())) == 1:
            screened[name] = "constant series"
        else:
            eligible[name] = current
    if len(eligible) < 2:
        raise ValueError("at least two eligible strategies are required")
    dates = sorted(set.intersection(*(set(series) for series in eligible.values())))
    if len(dates) < 4:
        raise ValueError("at least four common dates are required")
    retained = {}
    for name, series in eligible.items():
        aligned = [series[day] for day in dates]
        if len(set(aligned)) == 1:
            screened[name] = "constant after alignment"
        elif any(correlation(aligned, other) >= .95 for other in retained.values()):
            screened[name] = "positively correlated with an earlier retained strategy"
        else:
            retained[name] = aligned
    if not 2 <= len(retained) <= 5:
        raise ValueError("grid supports two to five retained strategies")

    def score(units):
        combined = [sum(u * value / 10 for u, value in zip(units, row))
                    for row in zip(*retained.values())]
        return variance(combined), units

    grids = (units for units in product(range(2, 7), repeat=len(retained))
             if sum(units) == 10)
    best_variance, best_units = min(map(score, grids))
    weights = dict(zip(retained, (unit / 10 for unit in best_units)))
    return {"synthetic": True, "aligned_dates": dates, "screened": screened,
            "weights": weights, "sample_variance": best_variance,
            "weight_concentration": sum(weight ** 2 for weight in weights.values())}


if __name__ == "__main__":
    print(json.dumps(allocate(OBSERVATIONS, cutoff=6), indent=2, sort_keys=True))
