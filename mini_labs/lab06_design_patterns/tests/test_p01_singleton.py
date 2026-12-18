import pytest

from labkit import load

m = load(__file__, "p01_singleton")


@pytest.fixture(autouse=True)
def clean_singleton():
    m.AppConfig.reset_for_tests()
    yield
    m.AppConfig.reset_for_tests()


def test_always_the_same_instance():
    assert m.AppConfig() is m.AppConfig()


def test_has_default_values():
    assert m.AppConfig().get("app_name") == "Shop"
    assert m.AppConfig().get("missing", "x") == "x"


def test_change_is_visible_everywhere():
    m.AppConfig().set("currency", "VND")
    assert m.AppConfig().get("currency") == "VND"


def test_state_leaks_unless_reset():
    m.AppConfig().set("debug", True)
    assert m.AppConfig().get("debug") is True
    m.AppConfig.reset_for_tests()
    assert m.AppConfig().get("debug") is None


def test_module_level_settings_is_simpler():
    assert m.settings.currency == "VND"
