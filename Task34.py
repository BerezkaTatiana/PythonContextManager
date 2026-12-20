import pytest

class FileManager:

    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None

    def __enter__(self):
        self.file = open(self.filename, self.mode)
        print("File is opened")
        return self.file

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.file is not None:
            self.file.close()
            print("File is closed")
        return False


with FileManager("test.txt", "w") as file:
    file.write("Hello")

def test_file_manager_success(capsys):
    with FileManager("test.txt", "w") as file:
        file.write("Hello")

    captured = capsys.readouterr()

    assert captured.out == (
        "File is opened\n"
        "File is closed\n"
    )

def test_file_manager_closed_file():
    with FileManager("test.txt", "w") as file:
        file.write("Hello")

    assert file.closed is True

def test_file_manager_exception(capsys):
    with pytest.raises(ValueError, match="Something went wrong"):
        with FileManager("test.txt", "w") as file:
            raise ValueError("Something went wrong")

    captured = capsys.readouterr()
    assert captured.out == (
        "File is opened\n"
        "File is closed\n"
    )