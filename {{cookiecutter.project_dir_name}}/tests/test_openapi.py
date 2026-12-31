import pytest


@pytest.mark.asyncio
async def test_openapi_uses_configured_title_and_version(test_client):
    resp = test_client.get('/openapi.json')
    assert 200 == resp.status_code
    schema = resp.json()
    assert '{{cookiecutter.app_name}}' == schema['info']['title']
    assert '{{cookiecutter.app_version}}' == schema['info']['version']
    assert '/health' in schema['paths']
    assert '/api/sample-resource-app/v1/sample-resource' in schema['paths']

    second = test_client.get('/openapi.json')
    assert 200 == second.status_code
    assert schema == second.json()
