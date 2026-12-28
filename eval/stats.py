"""Statistical helpers shared by the analysis scripts."""
import numpy as np
from scipy.stats import wilcoxon


def paired_test(x, y):
    """Paired two-sided Wilcoxon signed-rank test on per-function means.

    Returns (mean difference y - x, number of functions that differ, W, p).
    Differences are rounded first: 1 - 2/3 and 2/3 - 1/3 are the same difference, but as floating-point
    numbers they are not equal, so without rounding the test would rank tied differences as different.
    """
    diff = np.round(np.asarray(y, float) - np.asarray(x, float), 6)
    n = int(np.count_nonzero(diff))
    if n == 0:
        return float(diff.mean()), 0, float("nan"), 1.0
    r = wilcoxon(diff, zero_method="wilcox", alternative="two-sided")
    return float(diff.mean()), n, float(r.statistic), float(r.pvalue)


def holm(p_values):
    """Holm-adjusted p-values for one family of comparisons, in the input order."""
    adjusted, running = [0.0] * len(p_values), 0.0
    for rank, i in enumerate(np.argsort(p_values)):
        running = max(running, min(1.0, (len(p_values) - rank) * p_values[i]))
        adjusted[i] = running
    return adjusted
