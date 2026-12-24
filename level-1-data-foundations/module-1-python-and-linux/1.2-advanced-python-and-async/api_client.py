import argparse
import asyncio
import json
import time
from concurrent.futures import ThreadPoolExecutor
from urllib.request import urlopen

import aiohttp
from aiohttp import web

from mock_api import create_app


BASE_URL = "http://127.0.0.1:8765/customers"


async def fetch(session, url):
    # Async context manager closes the response automatically.
    async with session.get(url) as response:
        response.raise_for_status()
        return await response.json()


async def sequential(urls):
    results = []
    async with aiohttp.ClientSession() as session:
        for url in urls:
            # Wait for each request before starting the next.
            results.append(await fetch(session, url))
    return results


async def concurrent(urls):
    async with aiohttp.ClientSession() as session:
        # Create a task for each coroutine.
        tasks = [asyncio.create_task(fetch(session, url)) for url in urls]
        # Wait for all tasks; results retain the original URL order.
        return await asyncio.gather(*tasks)


def fetch_blocking(url):
    # A normal blocking HTTP request, suitable for a worker thread.
    with urlopen(url, timeout=10) as response:
        return json.load(response)


async def threaded(urls):
    loop = asyncio.get_running_loop()
    with ThreadPoolExecutor(max_workers=10) as executor:
        # Run blocking requests in threads instead of blocking this event loop.
        tasks = [
            loop.run_in_executor(executor, fetch_blocking, url)
            for url in urls
        ]
        return await asyncio.gather(*tasks)


async def benchmark(name, method, urls):
    start = time.perf_counter()
    results = await method(urls)
    elapsed = time.perf_counter() - start

    # Verify that every request returned the correct customer.
    expected = [{"id": i, "name": f"Customer {i}"}
                for i in range(1, len(urls) + 1)]
    if results != expected:
        raise ValueError(f"{name}: incomplete or incorrect results")

    print(f"{name:12} | {len(results)}/{len(urls)} succeeded | {elapsed:.3f}s")
    return elapsed


async def main(count):
    # Start the mock HTTP server in this process and on this event loop.
    runner = web.AppRunner(create_app())
    await runner.setup()
    try:
        site = web.TCPSite(runner, "127.0.0.1", 8765)
        await site.start()
        urls = [f"{BASE_URL}/{i}" for i in range(1, count + 1)]

        print(f"Testing {count} customer API endpoints")
        seq_time = await benchmark("Sequential", sequential, urls)
        async_time = await benchmark("Asyncio", concurrent, urls)
        thread_time = await benchmark("Threads", threaded, urls)

        speedup = seq_time / async_time
        print(f"Asyncio speedup: {speedup:.2f}x")
        print(f"Threads speedup: {seq_time / thread_time:.2f}x")
        if async_time >= seq_time:
            raise RuntimeError("Concurrent run was not faster")
        if count == 50 and speedup < 8:
            raise RuntimeError("50-call benchmark did not meet 8x target")
        print("PASS: all calls succeeded and asyncio was faster.")
    finally:
        await runner.cleanup()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compare API request runtimes")
    parser.add_argument("--count", type=int, choices=[10, 50], default=10)
    args = parser.parse_args()
    # Starts the event loop, runs main, then closes the loop.
    asyncio.run(main(args.count))
