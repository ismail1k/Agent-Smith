from src.services import Sandbox

def test_print():
    sandbox = Sandbox()
    assert sandbox.run("print(1 + 1)") == "2\n"
    sandbox.close()


test_print()