import pytest


@pytest.mark.asyncio
async def test_openapi_schema(test_client):
    resp = test_client.get('/openapi.json')
    assert 200 == resp.status_code

    schema = resp.json()
    assert '{{cookiecutter.app_name}}' == schema['info']['title']
    assert '{{cookiecutter.app_version}}' == schema['info']['version']
    assert '/api/sample-resource-app/v1/sample-resource' in schema['paths']

    assert schema == test_client.get('/openapi.json').json()
