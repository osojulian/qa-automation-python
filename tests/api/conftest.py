import os

import pytest

from api.booking_api import BookingApi


@pytest.fixture
def payload():
    return {
        "firstname": "Andrew",
        "lastname": "Krag",
        "totalprice": 345,
        "depositpaid": True,
        "bookingdates": {"checkin": "2020-01-01", "checkout": "2022-01-01"},
        "additionalneeds": "Breakfast",
    }


@pytest.fixture
def credentials():
    return {
        "username": os.getenv("BOOKER_USERNAME"),
        "password": os.getenv("BOOKER_PASSWORD"),
    }


@pytest.fixture
def token(credentials):

    booking_api = BookingApi()

    post_token = booking_api.create_token(credentials)

    assert post_token.status_code == 200

    assert "token" in post_token.json(), "Auth failed: no token in response"

    token = post_token.json()["token"]

    return token
