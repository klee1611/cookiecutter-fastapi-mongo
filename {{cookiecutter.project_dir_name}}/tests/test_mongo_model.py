from datetime import datetime
from uuid import UUID

from app.models.sample_resource_common import SampleResourceDB

RESOURCE_ID = UUID('5e8e793e-b7b6-4ad0-ba78-94445ef2a286')
CREATE_TIME = datetime(2020, 1, 1, 0, 0, 0)
UPDATE_TIME = datetime(2020, 1, 2, 0, 0, 0)


def test_from_mongo_maps_mongo_id_to_id():
    resource = SampleResourceDB.from_mongo({
        '_id': RESOURCE_ID,
        'name': 'name A',
        'create_time': CREATE_TIME,
        'update_time': UPDATE_TIME,
        'deleted': False,
    })

    assert RESOURCE_ID == resource.id
    assert 'name A' == resource.name


def test_from_mongo_returns_empty_input_unchanged():
    assert SampleResourceDB.from_mongo(None) is None
    assert {} == SampleResourceDB.from_mongo({})


def test_mongo_maps_id_to_mongo_id():
    resource = SampleResourceDB(
        id=RESOURCE_ID,
        name='name A',
        create_time=CREATE_TIME,
        update_time=UPDATE_TIME,
        deleted=False,
    )

    assert {
        '_id': RESOURCE_ID,
        'name': 'name A',
        'create_time': CREATE_TIME,
        'update_time': UPDATE_TIME,
        'deleted': False,
    } == resource.mongo()
