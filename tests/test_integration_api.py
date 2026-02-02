
import pytest
from app.app import create_app

@pytest.fixture()
def client():
    app = create_app()
    app.config["TESTING"] = True
    return app.test_client()

def test_post_and_get_user(client):
    response = client.post("/users", json={
        "name": "Wojciech",
        "lastname": "Oczkowski"
    })
    assert response.status_code == 201

    response = client.get("/users/1")
    assert response.status_code == 200
    assert response.json["name"] == "Wojciech"
