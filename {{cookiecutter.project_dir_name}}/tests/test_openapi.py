import pytest


@pytest.mark.asyncio
async def test_openapi_schema(test_client):
    resp = test_client.get('/openapi.json')
    assert resp.status_code == 200

    schema = resp.json()
    assert schema['info']['title'] == '{{cookiecutter.app_name}}'
    assert schema['info']['version'] == '{{cookiecutter.app_version}}'
    assert '/health' in schema['paths']
    assert '/api/sample-resource-app/v1/sample-resource' in schema['paths']

    assert test_client.get('/openapi.json').json() == schema
