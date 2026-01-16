from q2_cube import cube_number

def test_cube():
    result = cube_number(3)
    expected = "Cube: 27"
    assert result == expected
