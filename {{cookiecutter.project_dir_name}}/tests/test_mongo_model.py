from datetime import datetime
from uuid import UUID

import pytest

from app.models.sample_resource_common import SampleResourceDB


RESOURCE_ID = UUID('5e8e793e-b7b6-4ad0-ba78-94445ef2a286')
TIME = datetime(2020, 1, 1, 0, 0, 0)


def test_from_mongo_maps_underscore_id_to_id():
    resource = SampleResourceDB.from_mongo({
        '_id': RESOURCE_ID,
        'name': 'name A',
        'create_time': TIME,
        'update_time': TIME,
        'deleted': False,
    })

    assert RESOURCE_ID == resource.id
    assert 'name A' == resource.name
    assert TIME == resource.create_time
    assert resource.deleted is False


@pytest.mark.parametrize("empty", [None, {}])
def test_from_mongo_returns_empty_input_unchanged(empty):
    assert empty == SampleResourceDB.from_mongo(empty)


def test_mongo_round_trip_restores_underscore_id():
    doc = {
        '_id': RESOURCE_ID,
        'name': 'name A',
        'create_time': TIME,
        'update_time': TIME,
        'deleted': False,
    }

    assert doc == SampleResourceDB.from_mongo(dict(doc)).mongo()
