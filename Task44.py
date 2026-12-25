from contextlib import contextmanager
import tempfile
import os
import pytest

@contextmanager
def temporary_text_file(text):
    file = tempfile.NamedTemporaryFile(
        mode="w",
        suffix=".txt",
        delete=False
    )
    try:
        file.write(text)
        file.close()

        yield file.name
    finally:
        os.remove(file.name)

with temporary_text_file("Hello") as path:
    with open(path) as file:
        print(file.read())


def test_temporary_text_file_adding_text():
    with temporary_text_file("Hello") as path:
        with open(path) as file:
            assert file.read() == "Hello"


def test_temporary_text_file_remove():
    with temporary_text_file("Hello") as path:
        assert os.path.exists(path)

    assert not os.path.exists(path)

def test_temporary_text_file_remove_exception():
    with pytest.raises(ValueError):
        with temporary_text_file("Hello") as path:
            assert os.path.exists(path)
            raise ValueError

    assert not os.path.exists(path)