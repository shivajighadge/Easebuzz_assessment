"""
Task 2: Pytest Test Suite for JSONPlaceholder API
Comprehensive test suite with response time, schema validation, and parameterized tests
"""

import pytest
import requests
import time
from pydantic import BaseModel, Field, ValidationError
from typing import List


# Pydantic Models for Schema Validation
class Post(BaseModel):
    userId: int = Field(..., gt=0)
    id: int = Field(..., gt=0)
    title: str = Field(..., min_length=1)
    body: str = Field(..., min_length=1)


class Comment(BaseModel):
    postId: int = Field(..., gt=0)
    id: int = Field(..., gt=0)
    name: str = Field(..., min_length=1)
    email: str = Field(..., regex=r'^[\w\.-]+@[\w\.-]+\.\w+$')
    body: str = Field(..., min_length=1)


class User(BaseModel):
    id: int = Field(..., gt=0)
    name: str = Field(..., min_length=1)
    username: str = Field(..., min_length=1)
    email: str = Field(..., regex=r'^[\w\.-]+@[\w\.-]+\.\w+$')


# Base URL
BASE_URL = "https://jsonplaceholder.typicode.com"


class TestAPIPerformance:
    """Test API response time"""

    def test_posts_response_time(self):
        """Test that /posts endpoint responds within 2 seconds"""
        start_time = time.time()
        response = requests.get(f"{BASE_URL}/posts")
        end_time = time.time()

        response_time = end_time - start_time
        assert response_time < 2, f"Response time {response_time:.2f}s exceeded 2 seconds"
        assert response.status_code == 200

    def test_comments_response_time(self):
        """Test that /comments endpoint responds within 2 seconds"""
        start_time = time.time()
        response = requests.get(f"{BASE_URL}/comments")
        end_time = time.time()

        response_time = end_time - start_time
        assert response_time < 2, f"Response time {response_time:.2f}s exceeded 2 seconds"
        assert response.status_code == 200

    def test_users_response_time(self):
        """Test that /users endpoint responds within 2 seconds"""
        start_time = time.time()
        response = requests.get(f"{BASE_URL}/users")
        end_time = time.time()

        response_time = end_time - start_time
        assert response_time < 2, f"Response time {response_time:.2f}s exceeded 2 seconds"
        assert response.status_code == 200


class TestSchemaValidation:
    """Test API response schema validation using Pydantic"""

    def test_posts_schema_validation(self):
        """Validate /posts response schema"""
        response = requests.get(f"{BASE_URL}/posts")
        assert response.status_code == 200

        posts_data = response.json()
        assert len(posts_data) > 0, "No posts returned"

        # Validate first 10 posts
        for post_data in posts_data[:10]:
            try:
                Post(**post_data)
            except ValidationError as e:
                pytest.fail(f"Schema validation failed for post: {e}")

    def test_comments_schema_validation(self):
        """Validate /comments response schema"""
        response = requests.get(f"{BASE_URL}/comments")
        assert response.status_code == 200

        comments_data = response.json()
        assert len(comments_data) > 0, "No comments returned"

        # Validate first 10 comments
        for comment_data in comments_data[:10]:
            try:
                Comment(**comment_data)
            except ValidationError as e:
                pytest.fail(f"Schema validation failed for comment: {e}")

    def test_users_schema_validation(self):
        """Validate /users response schema"""
        response = requests.get(f"{BASE_URL}/users")
        assert response.status_code == 200

        users_data = response.json()
        assert len(users_data) > 0, "No users returned"

        # Validate all users
        for user_data in users_data:
            try:
                User(**user_data)
            except ValidationError as e:
                pytest.fail(f"Schema validation failed for user: {e}")

    def test_single_post_schema(self):
        """Validate single post schema"""
        response = requests.get(f"{BASE_URL}/posts/1")
        assert response.status_code == 200

        post_data = response.json()
        try:
            Post(**post_data)
        except ValidationError as e:
            pytest.fail(f"Schema validation failed: {e}")


class TestParameterizedEndpoints:
    """Parameterized tests for multiple endpoints"""

    @pytest.mark.parametrize("endpoint,expected_status", [
        ("/posts", 200),
        ("/comments", 200),
        ("/users", 200),
        ("/albums", 200),
        ("/photos", 200),
        ("/todos", 200),
    ])
    def test_endpoint_status_codes(self, endpoint, expected_status):
        """Test status codes for multiple endpoints"""
        response = requests.get(f"{BASE_URL}{endpoint}")
        assert response.status_code == expected_status, \
            f"Expected {expected_status} for {endpoint}, got {response.status_code}"

    @pytest.mark.parametrize("endpoint", ["/posts", "/comments", "/users"])
    def test_endpoints_return_json_list(self, endpoint):
        """Test that endpoints return JSON list"""
        response = requests.get(f"{BASE_URL}{endpoint}")
        assert response.status_code == 200

        data = response.json()
        assert isinstance(data, list), f"{endpoint} did not return a list"
        assert len(data) > 0, f"{endpoint} returned empty list"

    @pytest.mark.parametrize("endpoint,response_time_limit", [
        ("/posts", 2),
        ("/comments", 2),
        ("/users", 2),
    ])
    def test_endpoints_response_time(self, endpoint, response_time_limit):
        """Parameterized test for response time across endpoints"""
        start_time = time.time()
        response = requests.get(f"{BASE_URL}{endpoint}")
        end_time = time.time()

        response_time = end_time - start_time
        assert response_time < response_time_limit, \
            f"{endpoint} response time {response_time:.2f}s exceeded {response_time_limit}s"
        assert response.status_code == 200


class TestAPIFunctionality:
    """Test API functionality and data integrity"""

    def test_posts_count(self):
        """Test that posts endpoint returns expected number of posts"""
        response = requests.get(f"{BASE_URL}/posts")
        assert response.status_code == 200

        posts = response.json()
        assert len(posts) == 100, f"Expected 100 posts, got {len(posts)}"

    def test_users_count(self):
        """Test that users endpoint returns expected number of users"""
        response = requests.get(f"{BASE_URL}/users")
        assert response.status_code == 200

        users = response.json()
        assert len(users) == 10, f"Expected 10 users, got {len(users)}"

    def test_post_has_valid_user_id(self):
        """Test that posts have valid userId (1-10)"""
        response = requests.get(f"{BASE_URL}/posts")
        assert response.status_code == 200

        posts = response.json()
        for post in posts:
            assert 1 <= post['userId'] <= 10, \
                f"Invalid userId {post['userId']} in post {post['id']}"

    def test_content_type_header(self):
        """Test that API returns correct content type"""
        response = requests.get(f"{BASE_URL}/posts")
        assert response.status_code == 200
        assert 'application/json' in response.headers['Content-Type']

    @pytest.mark.parametrize("post_id", [1, 5, 10, 50, 100])
    def test_individual_posts(self, post_id):
        """Test fetching individual posts by ID"""
        response = requests.get(f"{BASE_URL}/posts/{post_id}")
        assert response.status_code == 200

        post = response.json()
        assert post['id'] == post_id


class TestErrorHandling:
    """Test API error handling"""

    def test_invalid_post_id(self):
        """Test that invalid post ID returns 404"""
        response = requests.get(f"{BASE_URL}/posts/9999")
        assert response.status_code == 404

    def test_invalid_endpoint(self):
        """Test that invalid endpoint returns 404"""
        response = requests.get(f"{BASE_URL}/invalid_endpoint")
        assert response.status_code == 404


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
