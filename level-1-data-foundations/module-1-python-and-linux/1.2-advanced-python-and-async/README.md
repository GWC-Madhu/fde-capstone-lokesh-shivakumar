# Concurrent API Client

FDE Level 1 | Module 1 | Topic 1.2 — Advanced Python & Async

## Use case

A data engineer needs to retrieve multiple customer records from an API. Instead
of waiting for every request one by one, the client can overlap network waits.

This project compares three ways to fetch the same customer records from a
local mock HTTP API. No API keys, cloud account or internet connection are
needed to run it after installing the dependency.

## Files

- `api_client.py` — sequential, asyncio and threaded clients; benchmark and validation
- `mock_api.py` — local customer API with a simulated 0.2-second response delay
- `requirements.txt` — Python dependency
- `results.txt` — actual results from the 10- and 50-call benchmarks

## Run

Use Python 3.10 or newer. From the repository folder:

```bash
python -m pip install -r requirements.txt
python api_client.py
```

The default test calls 10 distinct endpoints. Run the curriculum's larger
build exercise with:

```bash
python api_client.py --count 50
```

The client automatically starts and stops the local mock server on
127.0.0.1:8765. If that port is busy, stop the conflicting local service or
change the port in both BASE_URL and web.TCPSite.

## How it works

1. Start a mock server serving /customers/1 through /customers/50.
2. Run a sequential loop, awaiting each request one at a time.
3. Create asyncio tasks for the same URLs and await them together.
4. Run synchronous HTTP requests in a pool of 10 worker threads.
5. Validate that each method returned exactly the expected customer records.
6. Compare the elapsed time and report the speedup.

## Topic coverage

| Topic | Where to find it | Purpose |
|---|---|---|
| Event loop | asyncio.run(main(...)) | Starts, schedules and closes the async runtime |
| Coroutines and tasks | async def fetch; asyncio.create_task; gather | Schedules requests and collects results |
| Async context managers | async with ClientSession; async with session.get | Automatically manages session and response resources |
| Concurrency vs parallelism | sequential, concurrent, threaded | Asyncio overlaps I/O waits; threads can overlap blocking I/O, but this does not prove CPU parallelism |
| ThreadPoolExecutor | threaded; loop.run_in_executor | Offloads blocking HTTP requests to worker threads |

## Benchmark results

Actual local run with Python 3.12 and aiohttp 3.14.5 (see results.txt):

| Mode | 10 requests | 50 requests |
|---|---:|---:|
| Sequential | 2.034 s | 10.172 s |
| Asyncio | 0.211 s | 0.234 s |
| Threads | 0.244 s | 1.092 s |
| Asyncio speedup | 9.64x | 43.53x |

All three methods returned 10/10 and 50/50 expected records. The 50-request
run exceeded the curriculum build's 8x target. Speedup = sequential time /
asyncio time. These timings are for a controlled local I/O simulation; they
will vary by machine and do not predict real-world API performance.

## Prepare for the code review

- Why does calling an async function return a coroutine?
- What happens if we remove await from fetch?
- Why is sequential() still sequential even though it uses async/await?
- What is the difference between create_task and gather?
- How does async with clean up the HTTP session?
- Why is time.sleep(0.2) different from await asyncio.sleep(0.2)?
- Why is run_in_executor necessary for urlopen?
- Does concurrency always mean parallel execution?
- Why do we use perf_counter instead of counting requests?

**Live debug exercise:** Temporarily replace await asyncio.sleep(0.2) in
mock_api.py with time.sleep(0.2) (import time first), run the benchmark again,
and explain the slowdown. Restore the original non-blocking code afterward.

This is a learning capstone, not a production API client. Features such as
retry policies, rate limiting, authentication and monitoring are not included
to keep the code simple.
