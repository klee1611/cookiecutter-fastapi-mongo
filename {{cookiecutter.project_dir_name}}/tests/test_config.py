import pytest
from fastapi.testclient import TestClient


@pytest.mark.parametrize(
    "missing_setting",
    ['db_name', 'mongodb_url', 'max_db_conn_count', 'min_db_conn_count']
)
def test_startup_fails_when_setting_missing(
    env_setup, monkeypatch, missing_setting: str
):
    from app.server import app
    from app.conf.config import Config
    from app.error import InternalError
    monkeypatch.setitem(Config.app_settings, missing_setting, None)

    with pytest.raises(InternalError) as exc_info:
        with TestClient(app):
            pass

    resp = exc_info.value.gen_err_resp()
    assert 500 == resp.status_code
    assert b'"title":"Internal Error"' in resp.body
