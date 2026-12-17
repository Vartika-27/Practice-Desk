def register(client, email):
    response = client.post("/api/v1/auth/register", json={"email": email, "full_name": "Test Accountant", "password": "a-strong-test-password"})
    assert response.status_code == 201, response.text
    return response.json()


def auth(token):
    return {"Authorization": f"Bearer {token}"}


def test_register_login_and_me(client):
    result = register(client, "alice@example.com")
    assert result["token_type"] == "bearer"
    assert client.get("/api/v1/auth/me", headers=auth(result["access_token"])).status_code == 200
    login = client.post("/api/v1/auth/login", data={"username": "alice@example.com", "password": "a-strong-test-password"})
    assert login.status_code == 200


def test_firm_and_client_membership_isolation(client):
    alice = register(client, "alice@example.com")
    bob = register(client, "bob@example.com")
    alice_headers, bob_headers = auth(alice["access_token"]), auth(bob["access_token"])

    firm_response = client.post("/api/v1/firms", json={"name": "Alice Accounting"}, headers=alice_headers)
    assert firm_response.status_code == 201, firm_response.text
    firm_id = firm_response.json()["firm"]["id"]

    client_response = client.post(f"/api/v1/firms/{firm_id}/clients", json={"name": "Juniper Transit"}, headers=alice_headers)
    assert client_response.status_code == 201, client_response.text
    client_id = client_response.json()["id"]

    # Another registered user must not see the firm or its client workspace.
    assert client.get(f"/api/v1/firms/{firm_id}/membership", headers=bob_headers).status_code == 404
    assert client.get(f"/api/v1/firms/{firm_id}/clients", headers=bob_headers).status_code == 404
    assert client.get(f"/api/v1/firms/{firm_id}/clients/{client_id}/access", headers=bob_headers).status_code == 404


def test_only_owner_or_admin_can_create_client(client):
    owner = register(client, "owner@example.com")
    accountant = register(client, "accountant@example.com")
    owner_headers = auth(owner["access_token"])
    firm = client.post("/api/v1/firms", json={"name": "Firm"}, headers=owner_headers).json()["firm"]
    # An accountant cannot self-join a firm; owner/admin assignment is required.
    assert client.post(f"/api/v1/firms/{firm['id']}/clients", json={"name": "Blocked"}, headers=auth(accountant["access_token"])).status_code == 404


def test_owner_can_add_firm_member_and_assign_client(client):
    owner = register(client, "owner2@example.com")
    teammate = register(client, "teammate@example.com")
    owner_headers = auth(owner["access_token"])
    teammate_headers = auth(teammate["access_token"])
    firm = client.post("/api/v1/firms", json={"name": "Practice Two"}, headers=owner_headers).json()["firm"]
    firm_id = firm["id"]

    added = client.post(f"/api/v1/firms/{firm_id}/members", json={"email": "teammate@example.com", "role": "accountant"}, headers=owner_headers)
    assert added.status_code == 201, added.text
    workspace = client.post(f"/api/v1/firms/{firm_id}/clients", json={"name": "Meridian Venue Works"}, headers=owner_headers).json()
    assigned = client.post(f"/api/v1/firms/{firm_id}/clients/{workspace['id']}/members", json={"user_id": teammate["user"]["id"], "role": "accountant"}, headers=owner_headers)
    assert assigned.status_code == 201, assigned.text
    assert client.get(f"/api/v1/firms/{firm_id}/clients/{workspace['id']}/access", headers=teammate_headers).status_code == 200
