import pytest
from api.api_client import ApiClient

@pytest.fixture()
def api_client():
    print("I am in conftest.py to demonstrate fixture scope")
    return ApiClient()