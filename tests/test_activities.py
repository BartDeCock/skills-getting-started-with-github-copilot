"""
Tests for the GET /activities endpoint.

These tests verify that the activities list is returned correctly
with proper structure and all expected activities.
"""

import pytest


class TestGetActivities:
    """Test suite for the GET /activities endpoint."""

    def test_get_activities_returns_all_activities(self, client):
        """
        Test that GET /activities returns all 9 activities.
        
        AAA Pattern:
        - Arrange: TestClient is ready
        - Act: Make GET request to /activities
        - Assert: 200 status and 9 activities returned
        """
        # Arrange
        expected_activity_count = 9
        
        # Act
        response = client.get("/activities")
        activities = response.json()
        
        # Assert
        assert response.status_code == 200
        assert len(activities) == expected_activity_count

    def test_get_activities_contains_correct_activity_names(self, client):
        """
        Test that all expected activity names are present in the response.
        
        AAA Pattern:
        - Arrange: List of expected activity names
        - Act: Make GET request to /activities
        - Assert: All expected names are in response
        """
        # Arrange
        expected_activities = {
            "Chess Club",
            "Programming Class",
            "Gym Class",
            "Basketball Club",
            "Tennis Team",
            "Drama Club",
            "Art Studio",
            "Science Club",
            "Debate Team"
        }
        
        # Act
        response = client.get("/activities")
        activities = response.json()
        
        # Assert
        assert response.status_code == 200
        assert set(activities.keys()) == expected_activities

    def test_get_activities_has_correct_structure(self, client):
        """
        Test that each activity has the required fields with correct types.
        
        AAA Pattern:
        - Arrange: Expected structure for an activity
        - Act: Make GET request to /activities
        - Assert: Each activity has all required fields with correct types
        """
        # Arrange
        required_fields = {"description", "schedule", "max_participants", "participants"}
        
        # Act
        response = client.get("/activities")
        activities = response.json()
        
        # Assert
        assert response.status_code == 200
        for activity_name, activity_data in activities.items():
            assert isinstance(activity_data, dict)
            assert set(activity_data.keys()) == required_fields
            assert isinstance(activity_data["description"], str)
            assert isinstance(activity_data["schedule"], str)
            assert isinstance(activity_data["max_participants"], int)
            assert isinstance(activity_data["participants"], list)

    def test_get_activities_participants_are_strings(self, client):
        """
        Test that all participants in the response are email strings.
        
        AAA Pattern:
        - Arrange: Expected participant type
        - Act: Make GET request to /activities
        - Assert: All participants are non-empty strings
        """
        # Arrange
        # (no special setup needed)
        
        # Act
        response = client.get("/activities")
        activities = response.json()
        
        # Assert
        assert response.status_code == 200
        for activity_data in activities.values():
            for participant in activity_data["participants"]:
                assert isinstance(participant, str)
                assert len(participant) > 0
                assert "@" in participant  # Basic email validation

    def test_get_activities_contains_correct_participant_counts(self, client):
        """
        Test that activities show correct number of participants.
        
        AAA Pattern:
        - Arrange: Expected participant counts for each activity
        - Act: Make GET request to /activities
        - Assert: Participant counts match expectations
        """
        # Arrange
        expected_counts = {
            "Chess Club": 2,
            "Programming Class": 2,
            "Gym Class": 2,
            "Basketball Club": 1,
            "Tennis Team": 2,
            "Drama Club": 1,
            "Art Studio": 2,
            "Science Club": 2,
            "Debate Team": 1
        }
        
        # Act
        response = client.get("/activities")
        activities = response.json()
        
        # Assert
        assert response.status_code == 200
        for activity_name, expected_count in expected_counts.items():
            assert len(activities[activity_name]["participants"]) == expected_count
