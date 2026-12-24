from contextlib import contextmanager

@contextmanager
def temporary_dict_value(dict_name, key, value):
    old_value = dict_name.get(key)
    key_exists = key in dict_name

    try:
        dict_name[key] = value
        yield
    finally:
        if key_exists:
            dict_name[key] = old_value
        else:
            dict_name.pop(key, None)

config = {"timeout": 10}
with temporary_dict_value(config, "timeout", 30):
    print(config["timeout"])

print(config["timeout"])

def test_temporary_dict_value_new(capsys):
    config = {"timeout": 10}
    with temporary_dict_value(config, "timeout", 30):
        print(config["timeout"])

    captured = capsys.readouterr()
    assert captured.out == "30\n"

def test_temporary_dict_value_restore_old_value():
    config = {"timeout": 10}
    with temporary_dict_value(config, "timeout", 30):
        assert config["timeout"] == 30

    assert config["timeout"] == 10

def test_temporary_dict_value_restore_dict():
    config = {"timeout": 10}
    with temporary_dict_value(config, "mode", 15):
        assert config["mode"] == 15

    assert config == {"timeout": 10}