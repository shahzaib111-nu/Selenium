import pytest

from utils.helpers import load_json

# Data-driven test (no browser): one run per person in test_data/users.json -> "registration"
REGISTRATION = load_json("users.json")["registration"]


@pytest.mark.parametrize("person", REGISTRATION, ids=[p["name"] for p in REGISTRATION])
def test_registration_data(person):
    assert person["name"] != ""
    assert "@" in person["email"]
    assert person["age"] >= 18
