import pytest

class ExceptionLogger:

    def __init__(self, prefix = None):
        self.prefix = prefix

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            message = f"{exc_type.__name__}: {exc_val}"
            if self.prefix:
                message = f"{self.prefix}: {message}"
            print(message)

with ExceptionLogger():
    raise ValueError("Invalid data")

def test_exception_logger_exception_details(capsys):
    with pytest.raises(ValueError, match="Invalid data"):
        with ExceptionLogger():
            raise ValueError("Invalid data")

    captured = capsys.readouterr()
    assert "ValueError" in captured.out
    assert "Invalid data" in captured.out

def test_exception_logger_prefix_exist(capsys):
    with pytest.raises(ValueError, match="Invalid data"):
        with ExceptionLogger(prefix="[My APP]"):
            raise ValueError("Invalid data")

    captured = capsys.readouterr()
    assert "[My APP]" in captured.out

def test_exception_logger_propagate_exception():
    with pytest.raises(TypeError, match="Something wrong"):
        with ExceptionLogger():
            raise TypeError("Something wrong")