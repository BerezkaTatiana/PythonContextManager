import pytest

class IgnoreExceptions:

    def __init__(self, *exceptions):
        self.exceptions = exceptions

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None and issubclass(exc_type, self.exceptions):
            return True

with IgnoreExceptions(ValueError, KeyError):
    raise ValueError("Invalid")

print("Continue")

def test_ignore_exceptions_success():
    with IgnoreExceptions(ValueError, KeyError):
        raise ValueError("Invalid")

def test_ignore_exceptions_subclass():
    with IgnoreExceptions(ValueError, KeyError):
        raise UnicodeDecodeError("utf-8", b"\xff", 0, 1, "invalid")

def test_ignore_exceptions_fail():
    with pytest.raises(TypeError):
        with IgnoreExceptions(ValueError, KeyError):
            raise TypeError("Wrong type")