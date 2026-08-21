from fastapi.testclient import TestClient

from app.main import app
from app.database.connection import SessionLocal
from app.models.url import URL


client = TestClient(app)


def test_shorten_url():
    response = client.post(
        "/shorten",
        json={
            "url": "https://www.google.com"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert "short_code" in data
    assert "short_url" in data
    assert len(data["short_code"]) == 6

    db = SessionLocal()

    try:
        url = (
            db.query(URL)
            .filter(URL.short_code == data["short_code"])
            .first()
        )

        assert url is not None
        assert url.original_url == "https://www.google.com/"

        db.delete(url)
        db.commit()

    finally:
        db.close()




def test_redirect_to_original_url():
    db = SessionLocal()

    url = URL(
        original_url="https://example.com/",
        short_code="test01"
    )

    db.add(url)
    db.commit()
    db.refresh(url)

    db.close()

    try:
        response = client.get(
            "/test01",
            follow_redirects=False
        )

        assert response.status_code == 307
        assert response.headers["location"] == "https://example.com/"

        db = SessionLocal()

        updated_url = (
            db.query(URL)
            .filter(URL.short_code == "test01")
            .first()
        )

        assert updated_url is not None
        assert updated_url.click_count == 1

        db.delete(updated_url)
        db.commit()

        db.close()

    finally:
        db = SessionLocal()

        existing_url = (
            db.query(URL)
            .filter(URL.short_code == "test01")
            .first()
        )

        if existing_url:
            db.delete(existing_url)
            db.commit()

        db.close()






def test_invalid_url():
    response = client.post(
        "/shorten",
        json={
            "url": "this-is-not-a-valid-url"
        }
    )

    assert response.status_code == 422





def test_short_code_not_found():
    response = client.get(
        "/doesnotexist",
        follow_redirects=False
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Short URL not found"