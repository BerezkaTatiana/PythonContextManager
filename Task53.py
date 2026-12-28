import pytest
import os
import time
import tempfile

from contextlib import contextmanager, ExitStack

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


@contextmanager
def temporary_text_file(text, directory):
    file = tempfile.NamedTemporaryFile(
        mode="w",
        suffix=".txt",
        dir=directory,
        delete=False
    )

    path = file.name

    try:
        file.write(text)
        file.flush()
        yield path
    finally:
        file.close()
        if os.path.exists(path):
            os.remove(path)


class TestEnvironment:

    def __init__(self):
        self.duration = None

    def __enter__(self):
        self.stack = ExitStack()
        self.start = time.perf_counter()

        try:
            self.directory = self.stack.enter_context(
                tempfile.TemporaryDirectory()
            )

            self.stack.enter_context(
                temporary_env("TEST_MODE", "enabled")
            )

            self.file_path = self.stack.enter_context(
                temporary_text_file("Hello", self.directory)
            )

            return self

        except BaseException:
            self.duration = time.perf_counter() - self.start
            self.stack.close()
            raise

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.duration = time.perf_counter() - self.start

        return self.stack.__exit__(
            exc_type, exc_val, exc_tb
        )


with TestEnvironment() as env:
    print("Directory:", env.directory)
    print("Environment:", os.environ["TEST_MODE"])

    with open(env.file_path) as file:
        print("File content:", file.read())

print("Duration:", env.duration)

def test_environment_success():
    with TestEnvironment() as env:
        assert os.path.exists(env.directory)
        assert os.path.isdir(env.directory)
        assert os.environ["TEST_MODE"] == "enabled"
        assert os.path.exists(env.file_path)

        with open(env.file_path) as file:
            assert file.read() == "Hello"

        assert env.duration is None

    assert not os.path.exists(env.directory)
    assert not os.path.exists(env.file_path)

    assert isinstance(env.duration, float)
    assert env.duration >= 0

def test_environment_block_exception(monkeypatch):
    monkeypatch.setenv("TEST_MODE", "original")

    with pytest.raises(ValueError):
        with TestEnvironment() as env:
            directory = env.directory
            file_path = env.file_path

            assert os.path.exists(directory)
            assert os.path.exists(file_path)
            assert os.environ["TEST_MODE"] == "enabled"

            raise ValueError("Test error")

    assert not os.path.exists(directory)
    assert not os.path.exists(file_path)

    assert os.environ["TEST_MODE"] == "original"

def test_environment_setup_exception(monkeypatch):
    monkeypatch.setattr(
        "Task53.temporary_text_file",
        lambda *args, **kwargs: (_ for _ in ()).throw(
            ValueError("File creation error")
        )
    )

    with pytest.raises(ValueError, match="File creation error"):
        with TestEnvironment():
            pass

    assert "TEST_MODE" not in os.environ