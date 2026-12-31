from datetime import datetime
from uuid import UUID

import pytest

from app.models.sample_resource_common import SampleResourceDB


RESOURCE_ID = UUID('5e8e793e-b7b6-4ad0-ba78-94445ef2a286')
MONGO_DOC = {
    '_id': RESOURCE_ID,
    'name': 'name A',
    'create_time': datetime(2020, 1, 1, 0, 0, 0),
    'update_time': datetime(2020, 1, 2, 0, 0, 0),
    'deleted': False,
}


def test_from_mongo_maps_underscore_id_to_id():
    resource = SampleResourceDB.from_mongo(dict(MONGO_DOC))
    assert RESOURCE_ID == resource.id
    assert 'name A' == resource.name


def test_mongo_round_trip_restores_underscore_id():
    assert MONGO_DOC == SampleResourceDB.from_mongo(dict(MONGO_DOC)).mongo()


@pytest.mark.parametrize("data", [None, {}])
def test_from_mongo_returns_empty_input_unchanged(data):
    assert data == SampleResourceDB.from_mongo(data)
