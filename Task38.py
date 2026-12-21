from contextlib import contextmanager
import pytest

@contextmanager
def simple_context():
    try:
        print("enter")
        yield
    finally:
        print("exit")

with simple_context():
    raise ValueError
    print("Inside")

def test_simple_context_messages(capsys):
    with simple_context():
        print("Inside")

    captured = capsys.readouterr()

    assert captured.out == (
        "enter\n"
        "Inside\n"
        "exit\n"
    )

def test_simple_context_finally_on_exception(capsys):
    with pytest.raises(ValueError):
        with simple_context():
            raise ValueError

    captured = capsys.readouterr()
    assert captured.out == (
    "enter\n"
    "exit\n"
)