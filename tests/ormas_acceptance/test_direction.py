from objects.additionals.direction import Direction


def test_opposite_of_each_direction():
    assert Direction.LEFT.opposite is Direction.RIGHT
    assert Direction.RIGHT.opposite is Direction.LEFT
    assert Direction.UP.opposite is Direction.DOWN
    assert Direction.DOWN.opposite is Direction.UP
    assert Direction.NONE.opposite is Direction.NONE


def test_opposite_twice_is_identity():
    for direction in Direction:
        assert direction.opposite.opposite is direction
