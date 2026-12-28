"""
Tests for the POST /activities/{activity_name}/signup endpoint.

These tests verify signup functionality including success cases,
error handling, and data validation.
"""

import pytest


class TestSignup:
    """Test suite for the POST /activities/{activity_name}/signup endpoint."""

    def test_signup_new_participant_success(self, client):
        """
        Test that a new participant can successfully sign up for an activity.
        
        AAA Pattern:
        - Arrange: Valid activity name and new email
        - Act: Make POST request to signup endpoint
        - Assert: 200 status and participant added
        """
        # Arrange
        activity_name = "Chess Club"
        email = "new_student@mergington.edu"
        
        # Act
        response = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        
        # Assert
        assert response.status_code == 200
        assert "Signed up" in response.json()["message"]
        assert email in response.json()["message"]

    def test_signup_participant_added_to_list(self, client):
        """
        Test that a signed-up participant appears in the activities list.
        
        AAA Pattern:
        - Arrange: Valid activity name and new email
        - Act: Sign up participant, then get activities
        - Assert: Participant appears in the participant list
        """
        # Arrange
        activity_name = "Programming Class"
        email = "alice@mergington.edu"
        
        # Act
        client.post(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        response = client.get("/activities")
        activities = response.json()
        
        # Assert
        assert email in activities[activity_name]["participants"]

    def test_signup_increases_participant_count(self, client):
        """
        Test that signing up increases the participant count by 1.
        
        AAA Pattern:
        - Arrange: Get initial participant count
        - Act: Sign up new participant
        - Assert: Participant count increased by 1
        """
        # Arrange
        activity_name = "Gym Class"
        initial_response = client.get("/activities")
        initial_activities = initial_response.json()
        initial_count = len(initial_activities[activity_name]["participants"])
        
        # Act
        email = "bob@mergington.edu"
        client.post(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        final_response = client.get("/activities")
        final_activities = final_response.json()
        final_count = len(final_activities[activity_name]["participants"])
        
        # Assert
        assert final_count == initial_count + 1

    def test_signup_nonexistent_activity_returns_404(self, client):
        """
        Test that signing up for a non-existent activity returns 404.
        
        AAA Pattern:
        - Arrange: Non-existent activity name
        - Act: Make POST request with fake activity
        - Assert: 404 status and appropriate error message
        """
        # Arrange
        activity_name = "Fake Activity"
        email = "student@mergington.edu"
        
        # Act
        response = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        
        # Assert
        assert response.status_code == 404
        assert "Activity not found" in response.json()["detail"]

    def test_signup_duplicate_participant_returns_400(self, client):
        """
        Test that signing up twice with the same email returns 400.
        
        AAA Pattern:
        - Arrange: Use existing participant already in an activity
        - Act: Attempt to sign up the same email again
        - Assert: 400 status and appropriate error message
        """
        # Arrange
        activity_name = "Chess Club"
        email = "michael@mergington.edu"  # Already a participant in Chess Club
        
        # Act
        response = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        
        # Assert
        assert response.status_code == 400
        assert "already signed up" in response.json()["detail"].lower()

    def test_signup_same_email_different_activity_success(self, client):
        """
        Test that the same email can sign up for multiple different activities.
        
        AAA Pattern:
        - Arrange: Use an email not in first activity but in another
        - Act: Sign up email for a different activity
        - Assert: Success - same person can join multiple activities
        """
        # Arrange
        email = "michael@mergington.edu"  # Already in Chess Club
        activity_name = "Programming Class"  # Different activity
        
        # Act
        response = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        
        # Assert
        assert response.status_code == 200
        assert "Signed up" in response.json()["message"]

    def test_signup_with_special_characters_in_email(self, client):
        """
        Test that emails with valid special characters can sign up.
        
        AAA Pattern:
        - Arrange: Valid email with special characters (+, ., -)
        - Act: Make POST request with special character email
        - Assert: Signup succeeds
        """
        # Arrange
        activity_name = "Drama Club"
        email = "john.doe+test@mergington.edu"
        
        # Act
        response = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        
        # Assert
        assert response.status_code == 200
        assert email in response.json()["message"]
