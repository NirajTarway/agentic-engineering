from qualitylab.stats import clamp, label, mean, top


def test_mean():
    assert mean([2, 4, 6]) == 4
    assert mean([]) is None


def test_top():
    assert top([5, 1, 9, 7, 3]) == [9, 7, 5]
    assert top([5, 1, 9, 7, 3], n=2) == [9, 7]
    assert top([5, 1, 9, 7, 3], seen=[9]) == [7, 5, 3]


def test_top_does_not_remember_between_calls():
    assert top([1, 2, 3], seen=[3]) == [2, 1]
    assert top([1, 2, 3]) == [3, 2, 1]


def test_label_and_clamp():
    assert label(7, "task") == "task:7"
    assert clamp(5) == 10 and clamp(50) == 50 and clamp(500) == 90
