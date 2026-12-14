from minikv import handle_command

def test_handle_command():
    assert handle_command({}, "SET key value") == "OK"