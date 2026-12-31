import pytest


@pytest.mark.asyncio
async def test_openapi_schema(test_client):
    resp = test_client.get('/openapi.json')
    assert 200 == resp.status_code
    schema = resp.json()
    assert '{{cookiecutter.app_name}}' == schema['info']['title']
    assert '{{cookiecutter.app_version}}' == schema['info']['version']
    assert '/health' in schema['paths']

    second_resp = test_client.get('/openapi.json')
    assert 200 == second_resp.status_code
    assert schema == second_resp.json()
