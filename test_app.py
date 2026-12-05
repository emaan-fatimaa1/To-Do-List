from app import app, init_db


def test_homepage():
    client = app.test_client()

    response = client.get('/')

    assert response.status_code == 200


def test_get_tasks():
    init_db()

    client = app.test_client()

    response = client.get('/api/tasks')

    assert response.status_code == 200
    assert response.is_json
    assert isinstance(response.get_json(), list)

def test_add_task():
    init_db()

    client = app.test_client()

    response = client.post('/api/tasks', json={
        "task": "Learn Docker",
        "priority": "High",
        "due_date": "2026-12-10"
    })

    assert response.status_code == 200
    assert response.is_json
    assert response.get_json()["task"] == "Learn Docker"

def test_delete_task():
    init_db()

    client = app.test_client()

    response = client.post('/api/tasks', json={
        "task": "Temporary Task",
        "priority": "Low",
        "due_date": "2026-12-10"
    })

    task_id = response.get_json()["id"]

    delete_response = client.delete(f'/api/tasks/{task_id}')

    assert delete_response.status_code == 200
    assert delete_response.get_json()["message"] == "Task deleted successfully"