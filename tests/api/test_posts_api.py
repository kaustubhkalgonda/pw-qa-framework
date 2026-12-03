import pytest
from jsonschema.validators import validate


def test_get_post_has_json_content_type(api_client):
    response = api_client.get("/posts/1")
    assert response.status_code == 200
    assert "application/json" in response.headers["Content-Type"]


def test_get_post_matches_contract(api_client):
    schema = {
        "type": "object",
        "required": ["userId", "id", "title", "body"],
        "properties": {
            "title": {"type": "string"},
            "body": {"type": "string"},
            "userId": {"type": "integer"},
            "id": {"type": "integer"},
        },
    }
    response = api_client.get("/posts/1")
    validate(response.json(), schema)


def test_filter_posts_by_user(api_client):
    response = api_client.get("/posts", params={"userId": 1})
    assert response.status_code == 200
    posts = response.json()
    assert posts
    assert all(post["userId"] == 1 for post in posts)


def test_create_post(api_client):
    payload = {
        "title": "title of the post",
        "body": "body of the post",
        "userId": 1,
    }

    response = api_client.post("/posts", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == payload["title"]
    assert data["userId"] == payload["userId"]
    assert data["body"] == payload["body"]
    assert "id" in data


def test_get_missing_post_returns_404(api_client):
    response = api_client.get("/posts/999999")
    assert response.status_code == 404


@pytest.mark.parametrize("post_id", [1, 50, 100])
def test_get_post_by_id(api_client, post_id):
    response = api_client.get(f"/posts/{post_id}")
    assert response.status_code == 200
    assert response.json()["id"] == post_id
