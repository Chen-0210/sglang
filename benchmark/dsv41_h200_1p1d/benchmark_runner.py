"""Official benchmark with verified worker cache flush."""
import json
import os
import time

import requests
from sglang.benchmark import serving


def both(flush_cache_timeout=60):
    headers = {"Authorization": "Bearer " + os.environ["SGLANG_ADMIN_API_KEY"]}
    records = []
    for port in (30011, 30012):
        response = requests.post(
            f"http://127.0.0.1:{port}/flush_cache", headers=headers,
            params={"timeout": flush_cache_timeout}, timeout=90,
        )
        response.raise_for_status()
        if response.status_code != 200:
            raise RuntimeError(f"worker {port}: flush status {response.status_code}")
        records.append({"port": port, "status": response.status_code, "time": time.time()})
    return records


def flush_workers(base_url, backend, flush_cache_timeout=60, admin_api_key=None):
    print("VERIFIED_WORKER_FLUSH " + json.dumps(both(flush_cache_timeout)), flush=True)
    print("MEASURE_START " + json.dumps({"time": time.time()}), flush=True)


if __name__ == "__main__":
    print('VERIFIED_INITIAL_FLUSH '+json.dumps(both()),flush=True)
    serving.flush_server_cache = flush_workers
    serving.cli_main()
