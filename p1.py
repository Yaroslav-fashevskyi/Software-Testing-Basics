import random
import requests

# =========================
# CONFIG
# =========================
JOKE_API = "https://official-joke-api.appspot.com"
REST_API = "https://api.restful-api.dev/objects"
DUMMY_API = "https://dummyjson.com"

HEADERS_JSON = {
    "Content-Type": "application/json"
}

# Глобальна змінна для створеного об'єкта
created_object_id = None


# =========================
# TASK 1 - GET API TESTS
# =========================

def test_get_existing_joke_by_id():
    response = requests.get(f"{JOKE_API}/jokes/1")
    assert response.status_code == 200

    data = response.json()
    assert isinstance(data, dict)
    assert "id" in data
    assert data["id"] == 1


def test_get_non_existing_joke_by_id():
    response = requests.get(f"{JOKE_API}/jokes/999999")

    # API може повертати 404 або 200 з пустою/некоректною відповіддю
    assert response.status_code in [200, 404]

    if response.status_code == 200:
        data = response.json()
        # Якщо API все ж повернуло відповідь, перевіряємо що це не валідний жарт з таким ID
        if isinstance(data, dict) and "id" in data:
            assert data["id"] != 999999


def test_get_jokes_by_type():
    response = requests.get(f"{JOKE_API}/jokes/programming/ten")
    assert response.status_code == 200

    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0

    for joke in data:
        assert joke["type"] == "programming"


def test_length_of_ten_jokes():
    response = requests.get(f"{JOKE_API}/jokes/ten")
    assert response.status_code == 200

    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 10


def test_length_of_random_amount_of_random_jokes():
    amount = random.randint(1, 10)

    response = requests.get(f"{JOKE_API}/jokes/random/{amount}")
    assert response.status_code == 200

    data = response.json()
    assert isinstance(data, list)
    assert len(data) == amount


# =========================
# TASK 2 - POST / PUT / PATCH / DELETE
# =========================

def test_create_test_object():
    global created_object_id

    payload = {
        "name": "Test Object",
        "data": {
            "year": 2026,
            "price": 999,
            "CPU model": "Test CPU",
            "Hard disk size": "1 TB"
        }
    }

    response = requests.post(REST_API, json=payload, headers=HEADERS_JSON)
    assert response.status_code in [200, 201]

    data = response.json()
    assert "id" in data
    assert data["name"] == payload["name"]

    created_object_id = data["id"]
    assert created_object_id is not None


def test_get_created_object():
    global created_object_id
    assert created_object_id is not None, "Object ID is None. Run create test first."

    response = requests.get(f"{REST_API}/{created_object_id}")
    assert response.status_code == 200

    data = response.json()
    assert data["id"] == created_object_id
    assert data["name"] == "Test Object"


def test_full_update_created_object():
    global created_object_id
    assert created_object_id is not None, "Object ID is None. Run create test first."

    payload = {
        "name": "Updated Test Object",
        "data": {
            "year": 2027,
            "price": 1500,
            "CPU model": "Updated CPU",
            "Hard disk size": "2 TB"
        }
    }

    response = requests.put(
        f"{REST_API}/{created_object_id}",
        json=payload,
        headers=HEADERS_JSON
    )
    assert response.status_code == 200

    data = response.json()
    assert data["name"] == "Updated Test Object"
    assert data["data"]["year"] == 2027
    assert data["data"]["price"] == 1500


def test_partial_update_created_object():
    global created_object_id
    assert created_object_id is not None, "Object ID is None. Run create test first."

    payload = {
        "name": "Patched Object"
    }

    response = requests.patch(
        f"{REST_API}/{created_object_id}",
        json=payload,
        headers=HEADERS_JSON
    )
    assert response.status_code == 200

    data = response.json()
    assert data["name"] == "Patched Object"


def test_delete_created_object():
    global created_object_id
    assert created_object_id is not None, "Object ID is None. Run create test first."

    response = requests.delete(f"{REST_API}/{created_object_id}")
    assert response.status_code == 200

    data = response.json()
    assert "message" in data
    assert "deleted" in data["message"].lower()


# =========================
# TASK 3 - LOGIN VIA REST API
# =========================

def test_login_and_get_current_user():
    # 1. Витягнути всіх користувачів
    users_response = requests.get(f"{DUMMY_API}/users")
    assert users_response.status_code == 200

    users_data = users_response.json()
    assert "users" in users_data
    users = users_data["users"]
    assert len(users) > 0

    # 2. Взяти випадкового користувача
    random_user = random.choice(users)
    username = random_user["username"]
    password = random_user["password"]

    # 3. Логін
    login_payload = {
        "username": username,
        "password": password
    }

    login_response = requests.post(
        f"{DUMMY_API}/auth/login",
        json=login_payload,
        headers=HEADERS_JSON
    )
    assert login_response.status_code == 200

    login_data = login_response.json()
    assert "accessToken" in login_data

    access_token = login_data["accessToken"]

    # 4. Отримати поточного користувача
    me_response = requests.get(
        f"{DUMMY_API}/user/me",
        headers={
            "Authorization": f"Bearer {access_token}"
        }
    )
    assert me_response.status_code == 200

    me_data = me_response.json()
    assert me_data["username"] == username