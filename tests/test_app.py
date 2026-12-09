import pytest

from app import create_app


@pytest.fixture
def client():
	app = create_app({"TESTING": True})
	with app.test_client() as test_client:
		yield test_client


def test_health_returns_json_status(client):
	response = client.get("/health")

	assert response.status_code == 200
	assert response.get_json() == {"status": "ok"}


def test_create_and_list_task(client):
	response = client.post("/tasks", data={"title": "Write tests"}, follow_redirects=True)

	assert response.status_code == 200
	assert b"Write tests" in response.data
	assert b"Mark complete" in response.data


def test_complete_task(client):
	client.post("/tasks", data={"title": "Write tests"})

	response = client.post("/tasks/1/complete", follow_redirects=True)

	assert response.status_code == 200
	assert b"Completed" in response.data
	assert b"Mark complete" not in response.data


def test_delete_task(client):
	client.post("/tasks", data={"title": "Write tests"})

	response = client.post("/tasks/1/delete", follow_redirects=True)

	assert response.status_code == 200
	assert b"Write tests" not in response.data


def test_empty_title_is_not_added(client):
	response = client.post("/tasks", data={"title": "   "}, follow_redirects=True)

	assert response.status_code == 200
	assert b"No tasks yet" in response.data


def test_unknown_task_returns_not_found(client):
	response = client.post("/tasks/999/complete")

	assert response.status_code == 404
