from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_read_root():
    # Given: dzialajaca aplikacja (client)
    # When: wysylamy zapytanie GET na "/"
    response = client.get("/")
    # Then: dostajemy kod 200 i poprawna wiadomosc
    assert response.status_code == 200
    assert response.json() == {"message": "Backend dziala!"}
def test_fetch_currencies():
    # Given: dzialajaca aplikacja
    # When: wysylamy POST na /currencies/fetch (pobiera z NBP i zapisuje do bazy)
    response = client.post("/currencies/fetch")
    # Then: dostajemy kod 200 i odpowiedz zawiera informacje o pobranych danych
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "dodano_kursow" in data


def test_get_currencies():
    # Given: dzialajaca aplikacja (z danymi w bazie)
    # When: prosimy o liste wszystkich kursow
    response = client.get("/currencies")
    # Then: kod 200, a odpowiedz jest lista
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_grouped():
    # Given: dzialajaca aplikacja
    # When: prosimy o pogrupowane kursy USD
    response = client.get("/currencies/grouped/USD")
    # Then: kod 200, a odpowiedz jest slownikiem (struktura rok->kwartal->...)
    assert response.status_code == 200
    assert isinstance(response.json(), dict)