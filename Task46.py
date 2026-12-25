from contextlib import ExitStack
import pytest

def process_resources():
    with ExitStack() as stack:
        stack.callback(print, "Release resource A")
        stack.callback(print, "Release resource B")
        stack.callback(print, "Release resource C")

        print("Processing resources")

def test_process_resources_order(capsys):
    process_resources()
    captured = capsys.readouterr()
    assert captured.out == (
        "Processing resources\n"
        "Release resource C\n"
        "Release resource B\n"
        "Release resource A\n"
    )


def test_process_resources_exception(capsys):
    def process_resources():
        with ExitStack() as stack:
            stack.callback(print, "Release resource A")
            stack.callback(print, "Release resource B")
            stack.callback(print, "Release resource C")

            raise ValueError("Something went wrong")

    with pytest.raises(ValueError):
        process_resources()

    captured = capsys.readouterr()
    assert captured.out == (
        "Release resource C\n"
        "Release resource B\n"
        "Release resource A\n"
    )