from datetime import datetime
from uuid import UUID

import pytest

from app.models.sample_resource_common import SampleResourceDB


def mongo_doc() -> dict:
    return {
        '_id': UUID('5e8e793e-b7b6-4ad0-ba78-94445ef2a286'),
        'name': 'name A',
        'create_time': datetime(2021, 11, 10, 6, 12, 32),
        'update_time': datetime(2021, 11, 14, 23, 1, 24),
        'deleted': False,
    }


def test_from_mongo_maps_underscore_id_to_id():
    resource = SampleResourceDB.from_mongo(mongo_doc())

    assert resource.id == UUID('5e8e793e-b7b6-4ad0-ba78-94445ef2a286')
    assert resource.name == 'name A'
    assert resource.deleted is False


def test_mongo_round_trip_restores_underscore_id():
    resource = SampleResourceDB.from_mongo(mongo_doc())

    assert resource.mongo() == mongo_doc()


@pytest.mark.parametrize("data", [None, {}])
def test_from_mongo_returns_empty_input_unchanged(data):
    assert SampleResourceDB.from_mongo(data) == data
