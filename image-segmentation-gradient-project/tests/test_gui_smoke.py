import pytest

def test_gui_module_imports():
    try:
        import src.interface.gui as gui
    except Exception as exc:
        pytest.fail(f"GUI module should import without creating a window: {exc}")
    assert callable(gui.launch_gui)
