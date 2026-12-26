from app import app


def test_health():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
def test_add_and_list_expense():
    client = app.test_client()
    response = client.post("/expenses", json={"title": "Coffee", "amount": 5})
    assert response.status_code in (200, 201)

    response = client.get("/expenses")
    assert response.status_code == 200
    titles = [e["title"] for e in response.get_json()]
    assert "Coffee" in titles
