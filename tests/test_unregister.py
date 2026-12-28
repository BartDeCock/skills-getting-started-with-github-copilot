"""
Tests for the DELETE /activities/{activity_name}/signup endpoint.

These tests verify unregistration functionality including success cases,
error handling, and data validation.
"""

import pytest


class TestUnregister:
    """Test suite for the DELETE /activities/{activity_name}/signup endpoint."""

    def test_unregister_removes_participant(self, client):
        """
        Test that a participant can successfully unregister from an activity.
        
        AAA Pattern:
        - Arrange: Valid activity name and existing participant
        - Act: Make DELETE request to unregister endpoint
        - Assert: 200 status and participant removed
        """
        # Arrange
        activity_name = "Chess Club"
        email = "michael@mergington.edu"  # Already a participant
        
        # Act
        response = client.delete(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        
        # Assert
        assert response.status_code == 200
        assert "Unregistered" in response.json()["message"]
        assert email in response.json()["message"]

    def test_unregister_participant_removed_from_list(self, client):
        """
        Test that an unregistered participant no longer appears in the list.
        
        AAA Pattern:
        - Arrange: Valid activity and existing participant
        - Act: Unregister participant, then get activities
        - Assert: Participant not in participant list
        """
        # Arrange
        activity_name = "Programming Class"
        email = "emma@mergington.edu"  # Already a participant
        
        # Act
        client.delete(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        response = client.get("/activities")
        activities = response.json()
        
        # Assert
        assert email not in activities[activity_name]["participants"]

    def test_unregister_decreases_participant_count(self, client):
        """
        Test that unregistering decreases the participant count by 1.
        
        AAA Pattern:
        - Arrange: Get initial participant count
        - Act: Unregister existing participant
        - Assert: Participant count decreased by 1
        """
        # Arrange
        activity_name = "Gym Class"
        initial_response = client.get("/activities")
        initial_activities = initial_response.json()
        initial_count = len(initial_activities[activity_name]["participants"])
        
        # Act
        email = "john@mergington.edu"  # Already a participant
        client.delete(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        final_response = client.get("/activities")
        final_activities = final_response.json()
        final_count = len(final_activities[activity_name]["participants"])
        
        # Assert
        assert final_count == initial_count - 1

    def test_unregister_nonexistent_activity_returns_404(self, client):
        """
        Test that unregistering from a non-existent activity returns 404.
        
        AAA Pattern:
        - Arrange: Non-existent activity name
        - Act: Make DELETE request with fake activity
        - Assert: 404 status and appropriate error message
        """
        # Arrange
        activity_name = "Fake Activity"
        email = "student@mergington.edu"
        
        # Act
        response = client.delete(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        
        # Assert
        assert response.status_code == 404
        assert "Activity not found" in response.json()["detail"]

    def test_unregister_non_registered_participant_returns_400(self, client):
        """
        Test that unregistering a non-registered participant returns 400.
        
        AAA Pattern:
        - Arrange: Valid activity and email not in participant list
        - Act: Make DELETE request with non-registered email
        - Assert: 400 status and appropriate error message
        """
        # Arrange
        activity_name = "Tennis Team"
        email = "not_registered@mergington.edu"  # Not a participant
        
        # Act
        response = client.delete(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        
        # Assert
        assert response.status_code == 400
        assert "not registered" in response.json()["detail"].lower()

    def test_unregister_cannot_unregister_twice(self, client):
        """
        Test that unregistering the same participant twice returns 400 on second attempt.
        
        AAA Pattern:
        - Arrange: Valid participant to unregister
        - Act: Unregister once (success), unregister again (should fail)
        - Assert: First succeeds, second returns 400
        """
        # Arrange
        activity_name = "Drama Club"
        email = "maya@mergington.edu"  # Already a participant
        
        # Act - first unregister
        response1 = client.delete(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        
        # Act - second unregister (should fail)
        response2 = client.delete(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        
        # Assert
        assert response1.status_code == 200
        assert response2.status_code == 400
        assert "not registered" in response2.json()["detail"].lower()

    def test_unregister_with_special_characters_in_email(self, client):
        """
        Test that emails with special characters can unregister.
        
        AAA Pattern:
        - Arrange: First sign up with special character email, then unregister it
        - Act: Sign up special character email, then unregister
        - Assert: Unregister succeeds
        """
        # Arrange
        activity_name = "Art Studio"
        email = "jane.smith+art@mergington.edu"
        
        # First, sign up this participant
        client.post(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        
        # Act - now unregister
        response = client.delete(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        
        # Assert
        assert response.status_code == 200
        assert "Unregistered" in response.json()["message"]

    def test_unregister_other_participants_unaffected(self, client):
        """
        Test that unregistering one participant doesn't affect others in same activity.
        
        AAA Pattern:
        - Arrange: Get list of participants in an activity
        - Act: Unregister one specific participant
        - Assert: Only that participant is removed, others remain
        """
        # Arrange
        activity_name = "Tennis Team"
        email_to_remove = "ryan@mergington.edu"
        email_to_keep = "jessica@mergington.edu"
        
        # Act
        client.delete(
            f"/activities/{activity_name}/signup",
            params={"email": email_to_remove}
        )
        response = client.get("/activities")
        activities = response.json()
        
        # Assert
        assert email_to_remove not in activities[activity_name]["participants"]
        assert email_to_keep in activities[activity_name]["participants"]
