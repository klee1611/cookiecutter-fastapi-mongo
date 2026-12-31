import pytest
from fastapi.testclient import TestClient


@pytest.mark.parametrize(
    "setting",
    ['db_name', 'mongodb_url', 'max_db_conn_count', 'min_db_conn_count']
)
def test_startup_fails_without_required_setting(
    env_setup, monkeypatch, setting: str
):
    from app.conf.config import Config
    from app.error import InternalError
    from app.server import app

    monkeypatch.setitem(Config.app_settings, setting, None)
    with pytest.raises(InternalError):
        with TestClient(app):
            pass
