# Shift-left demo pipeline

Workflow: `.github/workflows/shift-left.yml`. App under test: `demo-app/` (clean on main, real Dockerfile).

```
PR -> SAST gate -> build image -> Container scan gate (that image)
                              \-> DAST gate (that image, running)
```

Each job fails on Critical/High and is a status check named **SAST gate**, **Container scan gate**, **DAST gate**.

## One-time setup
1. Secrets: `INVICTI_ASPM_HOST`, `INVICTI_ASPM_TOKEN`, `INVICTI_API_BASE_URL`, `INVICTI_API_TOKEN`.
2. In Invicti Platform, create a DAST target with URL `https://canary-aigp.brooks-security.com`; save its **asset ID** (the `assetId` in the URL) as repo variable `INVICTI_DAST_TARGET_ID`. The canary is provisioned by `terraform/aigp-canary.tf` in the infrastructure repo and must be applied first; the DAST job deploys the PR build there and scans it.
3. Make the `ghcr.io/littleseneca/aigp-demo-app` package public (or give ASPM pull access) so the container scanner can pull it.
4. Settings > Branches > protect `main` > require status checks: the three names above.

## Demo
1. Branch, add `os.system(request.args["c"])` (or string-concatenated SQL) to `demo-app/app.py`, open a PR: **SAST gate** goes red and blocks merge.
2. Fix it, push: gates go green, DAST evidence appears in the platform, all results are in Invicti.

## To verify on first run (not yet executed)
- `kdt` threshold flags and non-zero exit (`--threshold-crit/--threshold-high`).
- Whether `invictisast` scans the checkout or the repo linked in ASPM; if the latter, `vuln-lab/` needs excluding in the ASPM project so it does not trip the gate.
- `INVICTI_SCAN_AGENT=EphemeralAgent` reaching `demo-app` and the ScanCLI entrypoint path.
- `kondukto-scan.yml` (push) remains non-gating on purpose.
