from qualitylab.report import describe, summary


def test_summary():
    assert summary([2, 4, 6]) == "mean 4.0 top 6,4,2"


def test_describe():
    assert describe("task", 7) == "task:7"
