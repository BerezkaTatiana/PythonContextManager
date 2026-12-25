from contextlib import contextmanager, ExitStack
import pytest

@contextmanager
def open_files(files):
    with ExitStack() as stack:
        opened_files = []

        for path in files:
            file = stack.enter_context(open(path, "r"))
            opened_files.append(file)

        yield opened_files


with open_files(["a.txt", "b.txt"]) as files:
    for file in files:
        print(file.read())

def test_open_files_success():
    with open_files(["a.txt", "b.txt"]) as files:
        assert len(files) == 2
        assert all(not file.closed for file in files)

    assert all(file.closed for file in files)

def test_open_files_exception():
    with pytest.raises(FileNotFoundError):
        with open_files(["a.txt", "missing.txt"]):
            pass
