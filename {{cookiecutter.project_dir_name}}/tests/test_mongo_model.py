from uuid import UUID

import pytest

from app.models.create_sample_resource import CreateSampleResourceResp
from app.models.get_sample_resource import GetSampleResourceResp

RESOURCE_ID = UUID('5e8e793e-b7b6-4ad0-ba78-94445ef2a286')


def test_from_mongo_maps_mongo_id_to_id():
    resp = CreateSampleResourceResp.from_mongo({'_id': RESOURCE_ID})
    assert RESOURCE_ID == resp.id


def test_from_mongo_keeps_other_fields():
    resp = GetSampleResourceResp.from_mongo(
        {'_id': RESOURCE_ID, 'name': 'name A'}
    )
    assert 'name A' == resp.name


@pytest.mark.parametrize("data", [None, {}])
def test_from_mongo_returns_empty_input_unchanged(data):
    assert data is CreateSampleResourceResp.from_mongo(data)


def test_mongo_maps_id_to_mongo_id():
    assert {'_id': RESOURCE_ID} == \
        CreateSampleResourceResp(id=RESOURCE_ID).mongo()
