import pytest
from ormas_acceptance import run

CODE = (
    "import sys; from objects.additionals.direction import Direction; "
    "print(Direction[sys.argv[1]].opposite.name)"
)


@pytest.mark.parametrize("name, expected", [
    ("LEFT", "RIGHT"),
    ("RIGHT", "LEFT"),
    ("UP", "DOWN"),
    ("DOWN", "UP"),
    ("NONE", "NONE"),
])
def test_opposite_direction(name, expected):
    observed = run(["python3", "-c", CODE, name])
    assert observed["returncode"] == 0, observed["output"]
    assert observed["output"].strip() == expected
