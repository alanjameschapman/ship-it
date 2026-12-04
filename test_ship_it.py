from ship_it import is_new_best


def test_faster_time_is_new_best():
    assert is_new_best(250, 300)


def test_equal_time_is_not_a_new_best():
    assert not is_new_best(300, 300)
