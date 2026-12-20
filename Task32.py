import pytest

class ValueContext:
    def __init__(self, value):
        self.value = value

    def __enter__(self):
        return self.value

    def __exit__(self, exc_type, exc_val, exc_tb):
        pass

with ValueContext(100) as value:
    print(value)

def test_context_manager_value(capsys):
    with ValueContext(100) as value:
        print(value)

    captured = capsys.readouterr()

    assert captured.out == "100\n"

@pytest.mark.parametrize("value", [
    100,
    "Hello",
    10.5,
    True,
    None,
    [1, 2, 3],
    (1, 2, 3),
    {"name": "Tatiana"}
])
def test_context_manager_any_type(value):
    with ValueContext(value) as result:
        assert result == value