import pytest

class SimpleContext:
    def __enter__(self):
        print("Entering context")
        return self

    def __exit__(self, exc_type, exc_val, tb):
        print("Exiting context")


with SimpleContext():
    print("Inside")

with SimpleContext():
   raise TypeError("Something went wrong")


def test_context_manager_success(capsys):
    with SimpleContext():
        print("Inside")

    captured = capsys.readouterr()

    assert captured.out == (
        "Entering context\n"
        "Inside\n"
        "Exiting context\n"
    )

def test_context_manager_exception(capsys):
    with pytest.raises(TypeError, match="Something went wrong"):
        with SimpleContext():
            raise TypeError("Something went wrong")

    captured = capsys.readouterr()

    assert captured.out == (
        "Entering context\n"
        "Exiting context\n"
    )


