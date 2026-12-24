from contextlib import contextmanager
import os
import pytest

@contextmanager
def temporary_env(name, value):
    old_value = os.environ.get(name)

    try:
        os.environ[name] = value
        yield
    finally:
        if old_value is None:
            os.environ.pop(name, None)
        else:
            os.environ[name] = old_value

with temporary_env("TEST_MODE", "enabled"):
    print(os.environ["TEST_MODE"])



def test_temporary_env_new_value(capsys):
    with temporary_env("TEST_MODE", "enabled"):
        print(os.environ["TEST_MODE"])

    captured = capsys.readouterr()

    assert captured.out == "enabled\n"

def test_temporary_env_restore_after_exception():
    os.environ["TEST_MODE"] = "disabled"

    with pytest.raises(ValueError):
        with temporary_env("TEST_MODE", "enabled"):
            raise ValueError

    assert os.environ["TEST_MODE"] == "disabled"

def test_temporary_env_restore_old_value():
    os.environ["TEST_MODE"] = "disabled"

    with temporary_env("TEST_MODE", "enabled"):
        assert os.environ["TEST_MODE"] == "enabled"

    assert os.environ["TEST_MODE"] == "disabled"
