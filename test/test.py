#!/usr/bin/env python3
import concurrent.futures
import json
import os
import random
import time
from datetime import datetime

import requests

REPORT_FILE = "test_report.json"
TEST_URLS = [
    "https://api.github.com",
    "https://httpbin.org/get",
    "https://jsonplaceholder.typicode.com/posts/1",
]


def simulate_cpu_task(name: str) -> dict:
    """Simulate a CPU-bound task (random math and delay)."""
    start = time.time()
    n = random.randint(10**5, 5 * 10**5)
    s = sum(i * random.random() for i in range(n))
    duration = round(time.time() - start, 3)
    print(f"[{name}] CPU task completed in {duration}s")
    return {"task": name, "value": round(s, 2), "duration": duration}


def fetch_url(url: str) -> dict:
    """Perform a simple GET request and validate response."""
    try:
        response = requests.get(url, timeout=5)
        status = response.status_code
        data_type = type(response.json()) if "application/json" in response.headers.get("Content-Type", "") else None
        print(f"[FETCH] {url} -> {status} ({data_type.__name__ if data_type else 'non-JSON'})")
        return {"url": url, "status": status, "json": bool(data_type)}
    except Exception as e:
        print(f"[ERROR] Failed to fetch {url}: {e}")
        return {"url": url, "status": None, "error": str(e)}


def generate_report(results: dict):
    """Save the full results to JSON."""
    with open(REPORT_FILE, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\n✅ Report saved to {REPORT_FILE}")


def main():
    print(f"=== Complex Python Test Script ===")
    print(f"Run time: {datetime.utcnow().isoformat()}Z\n")

    results = {"urls": [], "cpu_tasks": [], "meta": {"hostname": os.uname().nodename, "timestamp": time.time()}}

    # Fetch URLs concurrently
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
        url_results = list(executor.map(fetch_url, TEST_URLS))
        results["urls"].extend(url_results)

    # Run simulated CPU tasks
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as executor:
        cpu_results = list(executor.map(simulate_cpu_task, [f"Task-{i}" for i in range(1, 4)]))
        results["cpu_tasks"].extend(cpu_results)

    # Generate local report
    generate_report(results)

    # Display quick summary
    ok_urls = sum(1 for u in results["urls"] if u.get("status") == 200)
    avg_duration = sum(t["duration"] for t in results["cpu_tasks"]) / len(results["cpu_tasks"])
    print(f"\nSummary: {ok_urls}/{len(TEST_URLS)} URLs OK, avg CPU task time = {avg_duration:.2f}s")


if __name__ == "__main__":
    main()
