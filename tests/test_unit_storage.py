
from app.storage import UserStorage

def test_create_user():
    storage = UserStorage()
    user = storage.create("Jan", "Kowalski")
    assert user["id"] == 1

def test_delete_user():
    storage = UserStorage()
    storage.create("Jan", "Kowalski")
    assert storage.delete(1) is True
    assert storage.delete(1) is False
