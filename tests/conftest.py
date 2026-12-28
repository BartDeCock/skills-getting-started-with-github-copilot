"""
Pytest configuration and fixtures for the activities management API tests.

This module provides reusable fixtures for test isolation and setup.
"""

import pytest
from fastapi.testclient import TestClient
from copy import deepcopy
from src.app import app, activities as original_activities


@pytest.fixture
def activities():
    """
    Fixture that provides a fresh copy of the activities database for each test.
    
    Uses deepcopy to ensure complete isolation between tests, preventing
    any test from affecting the state seen by other tests.
    """
    return deepcopy(original_activities)


@pytest.fixture
def client(activities, monkeypatch):
    """
    Fixture that provides a TestClient with an isolated activities database.
    
    Args:
        activities: Fresh copy of activities from the activities fixture
        monkeypatch: pytest's monkeypatch fixture for modifying module variables
        
    Returns:
        TestClient: A test client ready to make HTTP requests to the app
    """
    # Replace the app's activities with our isolated copy
    monkeypatch.setattr("src.app.activities", activities)
    
    return TestClient(app)
