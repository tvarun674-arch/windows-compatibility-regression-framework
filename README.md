# WinCompat Lab

Run trusted command-line cases repeatedly and record platform, exit checks and median wall time in report.json. Edit cases.json to target your own binaries. Set baseline_ms to a measured median and tolerance to 0.2 for a 20% budget. The timeout field is in seconds. A failed check returns exit code 1. Compare reports across Windows machines. Only run manifests you trust.

## Run locally

Use Python 3.12 in a virtual environment. Run from the repository root.

```powershell
python -m pip install -r requirements.txt
python -m unittest -v
python compat.py
```

The Windows workflow runs on pushes, pull requests and manual dispatch. Check the Actions log for results.
