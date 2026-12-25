from qualitylab.stats import label, mean, top


def summary(values: list[int]) -> str:
    """One line: the mean and the top three."""
    m = mean(values)
    return "mean " + str(round(m, 1)) + " top " + ",".join(str(v) for v in top(values))


def describe(kind: str, number: int) -> str:
    return label(number, kind)
