def test_openapi_schema_uses_app_title_and_version(test_client):
    resp = test_client.get('/openapi.json')

    assert 200 == resp.status_code
    schema = resp.json()
    assert {
        'title': '{{cookiecutter.app_name}}',
        'version': '{{cookiecutter.app_version}}',
    } == schema['info']
    assert '/health' in schema['paths']
    assert '/api/sample-resource-app/v1/sample-resource' in schema['paths']
    assert schema == test_client.get('/openapi.json').json()
