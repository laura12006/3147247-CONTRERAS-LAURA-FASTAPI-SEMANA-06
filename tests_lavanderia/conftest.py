import pytest
from fastapi.testclient import TestClient
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from lavanderia_api import app

@pytest.fixture(scope="module")
def client():
    """
    Cliente de testing para FastAPI Lavandería.
    """
    with TestClient(app) as c:
        yield c
