import statistics
import time

import requests


def run_performance_tests(base_url):

    url = f"{base_url}/api/health"

    samples = []

    for _ in range(20):

        start = time.perf_counter()

        requests.get(url, timeout=10)

        end = time.perf_counter()

        samples.append((end - start) * 1000)

    samples.sort()

    return {
        "requests": len(samples),
        "average_ms": round(statistics.mean(samples), 2),
        "minimum_ms": round(min(samples), 2),
        "maximum_ms": round(max(samples), 2),
        "median_ms": round(statistics.median(samples), 2),
        "p95_ms": round(samples[int(len(samples) * 0.95) - 1], 2),
    }
