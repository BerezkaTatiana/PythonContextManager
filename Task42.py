from contextlib import contextmanager
import os
import tempfile
import pytest

@contextmanager
def change_directory(temp_dir):
    current_dir = os.getcwd()
    try:
        os.chdir(temp_dir)
        yield
    finally:
        os.chdir(current_dir)

with change_directory(tempfile.gettempdir()):
    print(os.getcwd())

print(os.getcwd())

def test_change_directory_to_temporary(capsys):
    with change_directory(tempfile.gettempdir()):
        print(os.getcwd())

    captured = capsys.readouterr()
    assert captured.out == tempfile.gettempdir() + "\n"

def test_change_directory_restore_current():
    current_dir = os.getcwd()
    with change_directory(tempfile.gettempdir()):
        assert os.getcwd() == tempfile.gettempdir()

    assert os.getcwd() == current_dir

def test_change_directory_restore_after_exception():
    current_dir = os.getcwd()
    with pytest.raises(ValueError):
        with change_directory(tempfile.gettempdir()):
            assert os.getcwd() == tempfile.gettempdir()
            raise ValueError

    assert os.getcwd() == current_dir