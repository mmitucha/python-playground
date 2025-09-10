
"""
Python User Fetch Example - Synchronous Variant

This script demonstrates the synchronous approach for fetching user data.

Variant: Synchronous
- Each user is fetched one after another in a blocking loop.
- Results are written to a shared dictionary.

Pros:
- Simple and easy to understand.
- No concurrency issues.

Cons:
- Slow for large numbers of users or slow endpoints.
- Does not utilize parallelism.

See also:
- get_users_async.py: Async variant using a shared object for results.
- get_users_async_return.py: Async variant using return value.

Usage:
    python get_users_sync.py
Requirements:
    - httpx
    - Python 3.7+
Author: [Your Name]
Date: 2025-09-10
"""
import httpx
import time
import logging
import socket

USERS = [
    "599f4ae9-7ed0-486e-a3db-ce8f3ead523d",
    "ad9852cb-099b-4fbf-b9c6-cc4eeb6e49fd",
    "f6f00a51-9903-45fc-b5cb-2494e3cae550",
    "19b7b9eb-b3f7-4644-8dcc-100ea3c574b6",
    "18c29883-0642-4687-bc4d-839015c42a04",
    "e3f0cee2-8ed3-47ec-bda8-34ac4df48d49",
    "0bea20be-61c3-4e2d-99d9-d0813b385258",
    "d874d6d9-49e0-4a06-b94a-39b63dc3e6f0",
    "420d8871-20ab-45a0-a946-e0a385418144",
    "169fe8ff-c776-40ce-99bb-c88aa1dcc49f"
]

logging.basicConfig(
        level=logging.DEBUG,
        format="%(asctime)s | %(levelname)s | %(funcName)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )
logging.getLogger("httpx").setLevel(logging.WARNING)
logging.getLogger("httpcore").setLevel(logging.WARNING)


def fetch_user(client, user_id, results):
    url = f"http://localhost:3000/users/{user_id}"
    method = "GET"
    start = time.monotonic()
    response = client.get(url)
    duration = time.monotonic() - start
    logging.debug(f"Request: {method} {url} | Status: {response.status_code} | Time: {duration:.3f}s")
    if response.status_code == 200:
        try:
            data = response.json()
            username = data.get('username', None)
            results[user_id] = username
        except Exception as e:
            logging.debug(f"Error parsing response for {user_id}: {e}")
            results[user_id] = None
    else:
        results[user_id] = None


def main():
    script_start = time.monotonic()
    results = {}
    with httpx.Client() as client:
        # Step 1: Fetch all users
        all_users_response = client.get("http://localhost:3000/users")
        if all_users_response.status_code != 200:
            print("Failed to fetch users list.")
            return
        all_users = all_users_response.json()
        user_ids = [user["id"] for user in all_users]
        # Step 2: Fetch each user by id
        detail_start = time.monotonic()
        for user_id in user_ids:
            fetch_user(client, user_id, results)
        detail_duration = time.monotonic() - detail_start
    for user_id, username in results.items():
        print(f"    {user_id}: {username}")
    print(f"Total requests: {len(results)}")
    print(f"User detail fetch time: {detail_duration:.3f}s")

if __name__ == "__main__":
    main()
