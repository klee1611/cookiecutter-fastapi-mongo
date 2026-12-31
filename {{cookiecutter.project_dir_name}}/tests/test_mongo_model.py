from uuid import UUID

import pytest

from app.models.create_sample_resource import CreateSampleResourceResp
from app.models.get_sample_resource import GetSampleResourceResp

RESOURCE_ID = UUID('5e8e793e-b7b6-4ad0-ba78-94445ef2a286')


def test_from_mongo_maps_underscore_id_to_id():
    model = CreateSampleResourceResp.from_mongo({'_id': RESOURCE_ID})
    assert RESOURCE_ID == model.id


def test_from_mongo_keeps_other_fields():
    model = GetSampleResourceResp.from_mongo(
        {'_id': RESOURCE_ID, 'name': 'name A'}
    )
    assert 'name A' == model.name


@pytest.mark.parametrize("data", [{}, None])
def test_from_mongo_returns_empty_input_unchanged(data):
    assert data == CreateSampleResourceResp.from_mongo(data)


def test_mongo_maps_id_to_underscore_id():
    assert {'_id': RESOURCE_ID} == CreateSampleResourceResp(
        id=RESOURCE_ID
    ).mongo()


def test_mongo_round_trip():
    doc = CreateSampleResourceResp(id=RESOURCE_ID).mongo()
    assert RESOURCE_ID == CreateSampleResourceResp.from_mongo(doc).id
