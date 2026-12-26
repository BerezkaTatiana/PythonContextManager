import pytest

class ReentrantContext:

    def __init__(self, depth=0):
        self.depth = depth

    def __enter__(self):
        self.depth +=1
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.depth > 0:
            self.depth -=1


context = ReentrantContext()

with context:
    print(context.depth)
    with context:
        print(context.depth)
    print(context.depth)

print(context.depth)


def test_single_entry():
    context = ReentrantContext()

    with context:
        assert context.depth == 1

    assert context.depth == 0

def test_nested_entry():
    context = ReentrantContext()

    with context:
        assert context.depth == 1

        with context:
            assert context.depth == 2

        assert context.depth == 1

    assert context.depth == 0

def test_depth_after_exception():
    context = ReentrantContext()

    with pytest.raises(ValueError):
        with context:
            assert context.depth == 1

            with context:
                assert context.depth == 2
                raise ValueError("Something went wrong")

    assert context.depth == 0
