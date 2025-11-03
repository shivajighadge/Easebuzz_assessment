"""
Task 1: API Automation Using Requests
Fetch posts from JSONPlaceholder API and validate responses
"""

import requests
import json


def fetch_all_posts():
    """Fetch all posts from the API"""
    url = "https://jsonplaceholder.typicode.com/posts"

    print("Fetching all posts from API...")
    response = requests.get(url)

    # Validate response status code
    assert response.status_code == 200, f"Expected status code 200, got {response.status_code}"
    print(f"✓ Response status code: {response.status_code}")

    return response.json()


def validate_post_schema(posts):
    """Verify each post contains required keys"""
    required_keys = {'userId', 'id', 'title', 'body'}

    print(f"\nValidating schema for {len(posts)} posts...")
    for index, post in enumerate(posts, 1):
        post_keys = set(post.keys())
        assert required_keys.issubset(post_keys), \
            f"Post {index} missing required keys. Expected: {required_keys}, Got: {post_keys}"

    print(f"✓ All posts contain required keys: {required_keys}")


def save_first_five_posts(posts, filename="first_5_posts.json"):
    """Save the first 5 posts to a JSON file"""
    first_five = posts[:5]

    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(first_five, f, indent=4, ensure_ascii=False)

    print(f"\n✓ First 5 posts saved to '{filename}'")
    return first_five


def main():
    """Main execution function"""
    print("=" * 60)
    print("API AUTOMATION - JSONPlaceholder Posts")
    print("=" * 60)

    try:
        # Fetch all posts
        posts = fetch_all_posts()
        print(f"Total posts fetched: {len(posts)}")

        # Validate schema
        validate_post_schema(posts)

        # Save first 5 posts
        first_five = save_first_five_posts(posts)

        print("\n" + "=" * 60)
        print("SUMMARY - First 5 Posts:")
        print("=" * 60)
        for post in first_five:
            print(f"\nPost ID: {post['id']}")
            print(f"User ID: {post['userId']}")
            print(f"Title: {post['title']}")
            print(f"Body: {post['body'][:50]}...")

        print("\n" + "=" * 60)
        print("✓ All validations passed successfully!")
        print("=" * 60)

    except AssertionError as e:
        print(f"\n✗ Validation failed: {e}")
        raise
    except requests.RequestException as e:
        print(f"\n✗ API request failed: {e}")
        raise
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")
        raise


if __name__ == "__main__":
    main()
