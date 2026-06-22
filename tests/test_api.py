def test_register_and_login(client):
    response = client.post(
        "/api/v1/auth/register",
        json={"username": "user1", "password": "password123"}
    )
    assert response.status_code == 201
    data = response.json()
    assert data["username"] == "user1"
    assert data["role"] == "admin"  

    response_emp = client.post(
        "/api/v1/auth/register",
        json={"username": "employee1", "password": "password123"}
    )
    assert response_emp.status_code == 201
    assert response_emp.json()["role"] == "employee"

    login_response = client.post(
        "/api/v1/auth/login",
        data={"username": "employee1", "password": "password123"}
    )
    assert login_response.status_code == 200
    token_data = login_response.json()
    assert "access_token" in token_data
    assert token_data["token_type"] == "bearer"


def test_rooms_and_booking_logic(client):
    client.post(
        "/api/v1/auth/register",
        json={"username": "user1", "password": "password1"}
    )
    login_resp = client.post(
        "/api/v1/auth/login",
        data={"username": "user1", "password": "password1"}
    )
    token = login_resp.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    test_date = "2025-06-01"
    resp = client.get(f"/api/v1/rooms/availability?booking_date={test_date}", headers=headers)
    assert resp.status_code == 200
    rooms = resp.json()
    assert len(rooms) > 0
    
    room_id = rooms[0]["id"]
    slot_id = rooms[0]["slots"][0]["id"]

    booking_resp = client.post(
        "/api/v1/bookings",
        json={"room_id": room_id, "slot_id": slot_id, "booking_date": test_date},
        headers=headers
    )
    assert booking_resp.status_code == 201
    booking_data = booking_resp.json()
    assert booking_data["room_id"] == room_id
    assert booking_data["slot_id"] == slot_id

    double_resp = client.post(
        "/api/v1/bookings",
        json={"room_id": room_id, "slot_id": slot_id, "booking_date": test_date},
        headers=headers
    )
    assert double_resp.status_code == 400
    assert double_resp.json()["detail"] == "Этот временной слот на выбранную дату уже занят"