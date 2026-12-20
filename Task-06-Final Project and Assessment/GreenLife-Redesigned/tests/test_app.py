import csv
import io
import pytest
import app as greenlife


@pytest.fixture
def client(tmp_path, monkeypatch):
    test_database = tmp_path / "test_greenlife.db"

    monkeypatch.setattr(
        greenlife, "DATABASE", str(test_database)
    )

    greenlife.init_db()
    greenlife.app.config["TESTING"] = True

    with greenlife.app.test_client() as test_client:
        yield test_client


def test_dashboard_opens(client):
    response = client.get("/")
    assert response.status_code == 200


def test_add_valid_activity(client):
    response = client.post("/add", data={
        "activity_type": "Train",
        "amount": "50",
        "activity_date": "2026-12-20",
        "notes": "College travel"
    })

    assert response.status_code == 302

    with greenlife.get_db() as conn:
        record = conn.execute(
            "SELECT * FROM activities"
        ).fetchone()

    assert record is not None
    assert record["activity_type"] == "Train"
    assert record["co2_kg"] == 2.0


def test_invalid_amount_is_rejected(client):
    response = client.post("/add", data={
        "activity_type": "Car",
        "amount": "-10",
        "activity_date": "2026-12-20",
        "notes": "Invalid amount"
    })

    assert response.status_code == 302

    with greenlife.get_db() as conn:
        count = conn.execute(
            "SELECT COUNT(*) FROM activities"
        ).fetchone()[0]

    assert count == 0


def test_csv_export(client):
    client.post("/add", data={
        "activity_type": "Electricity",
        "amount": "100",
        "activity_date": "2026-12-20",
        "notes": "Home electricity"
    })

    response = client.get("/export-csv")

    assert response.status_code == 200
    assert "text/csv" in response.content_type
    assert "attachment" in response.headers["Content-Disposition"]

    content = response.data.decode("utf-8-sig")
    rows = list(csv.reader(io.StringIO(content)))

    assert rows[0][0] == "Activity Type"
    assert rows[1][0] == "Electricity"
    assert rows[1][2] == "kWh"
    assert rows[1][5] == "70.0"