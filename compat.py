import json
import platform
import statistics
import subprocess
import sys
import time
from pathlib import Path


def run(case):
    command = [sys.executable if part == '{python}' else part for part in case['argv']]
    samples = []
    for _ in range(case.get('repeat', 3)):
        start = time.perf_counter()
        try:
            proc = subprocess.run(command, timeout=case.get('timeout', 10),
                                  capture_output=True, text=True, errors='replace')
        except (OSError, subprocess.TimeoutExpired) as error:
            return dict(passed=False, error=type(error).__name__)
        samples.append(round(1000*(time.perf_counter()-start), 3))
        if proc.returncode != case.get('exit', 0) or case.get('contains','') not in proc.stdout:
            return dict(passed=False, exit=proc.returncode, error='Output or exit mismatch')
    median = statistics.median(samples)
    limit = case.get('baseline_ms', float('inf'))*(1+case.get('tolerance', .20))
    return dict(passed=median <= limit, median_ms=median, samples_ms=samples)


if __name__ == '__main__':
    cases = json.loads(Path('cases.json').read_text())
    results = {name: run(case) for name, case in cases.items()}
    report = dict(os=platform.platform(), architecture=platform.machine(), results=results)
    text = json.dumps(report, indent=2)
    Path('report.json').write_text(text)
    print(text)
    sys.exit(int(not all(r['passed'] for r in results.values())))
