

"""
Python User Fetch Example - Async (shared object) Variant

This script demonstrates the async/await approach using a shared object (dict) for results.

Variant: Async with shared object
- Each coroutine writes its result to a shared dictionary.
- All coroutines run in parallel, updating the shared object.

Pros:
- Can stream results as they arrive (if needed).
- Useful for updating shared state from multiple coroutines.

Cons:
- Shared mutable state can be error-prone in complex scenarios.
- Slightly less idiomatic for simple batch fetches.

See also:
- get_users_async_return.py: Async variant using return value.
- get_users_sync.py: Synchronous variant for comparison.

Usage:
    python get_users_async.py
Requirements:
    - httpx
    - Python 3.7+
Author: [Your Name]
Date: 2025-09-10
"""
import asyncio
import httpx
import time
import logging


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


async def fetch_user(client, user_id, results):
    url = f"http://localhost:3000/users/{user_id}"
    method = "GET"
    start = time.monotonic()
    response = await client.get(url)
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


async def main():
    logging.basicConfig(
        level=logging.DEBUG,
        format="%(asctime)s | %(levelname)s | %(funcName)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )
    logging.getLogger("httpx").setLevel(logging.WARNING)    # suppress httpx response_closed.complete logs
    logging.getLogger("httpcore").setLevel(logging.WARNING) # suppress httpcore close/response logs
    script_start = time.monotonic()
    results = {}
    async with httpx.AsyncClient() as client:
        # Step 1: Fetch all users
        all_users_response = await client.get("http://localhost:3000/users")
        if all_users_response.status_code != 200:
            print("Failed to fetch users list.")
            return
        all_users = all_users_response.json()
        user_ids = [user["id"] for user in all_users]
        # Step 2: Fetch each user by id
        detail_start = time.monotonic()
        tasks = [fetch_user(client, user_id, results) for user_id in user_ids]
        await asyncio.gather(*tasks)
        detail_duration = time.monotonic() - detail_start
    print("Results (id: name):")
    for user_id, username in results.items():
        print(f"    {user_id}: {username}")
    print(f"Total requests: {len(results)}")
    print(f"User detail fetch time: {detail_duration:.3f}s")

if __name__ == "__main__":
    asyncio.run(main())