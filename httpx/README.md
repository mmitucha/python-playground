# Python HTTPX User Fetch Scripts

This repo contains three example scripts for fetching user data from an HTTP API using Python and httpx:

- `get_users_sync.py`: Synchronous version
- `get_users_async.py`: Async version (shared object)
- `get_users_async_return.py`: Async version (return values)

Each script first fetches a list of users, then fetches details for each user by ID.

## Testing with Mockoon and Docker

You can test these scripts using a mock API with Mockoon. If you have a `mockoon-data.json` file, run:

```bash
docker run -d --mount type=bind,source=$(pwd)/mockoon-data.json,target=/data,readonly -p 3000:3000 mockoon/cli:latest -d /data -p 3000
```

This will start a mock API server on port 3000. The scripts will connect to `http://localhost:3000` by default.

## Requirements
- Python 3.7+
- httpx (`pip install httpx`)

## Usage
Run any script, e.g.:
```bash
python get_users_sync.py
python get_users_async.py
python get_users_async_return.py
```
