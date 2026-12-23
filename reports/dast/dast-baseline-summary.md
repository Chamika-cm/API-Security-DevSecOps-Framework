# DAST Baseline Summary — Week 3

- **Target:** `http://host.docker.internal:8888` (crAPI)
- **Tools:** OWASP ZAP Baseline (`ghcr.io/zaproxy/zaproxy:stable`), Nuclei (`projectdiscovery/nuclei:latest`)

## 1. OWASP ZAP Baseline Results
- **Config:** `security/dast/zap-rules.tsv`
- **Reports:** `reports/dast/zap-report.html`, `reports/dast/zap-report.json`
- **Summary:** `FAIL-NEW: 0` | `WARN-NEW: 7` | `INFO: 0` | `IGNORE: 2` | `PASS: 59` (12 URLs scanned)
- **Ignored Rules:**
  - `10021` — X-Content-Type-Options Header Missing
  - `10096` — Timestamp Disclosure - Unix
- **Warnings to Track:**
  - `10020` — Missing Anti-clickjacking Header
  - `10036` — Server Leaks Version Information via "Server" HTTP Response Header Field
  - `10038` — Content Security Policy (CSP) Header Not Set
  - `10049` — Storable and Cacheable Content
  - `10063` — Permissions Policy Header Not Set
  - `10109` — Modern Web Application
  - `90004` — Cross-Origin-Embedder-Policy Header Missing or Invalid

## 2. Nuclei Baseline Results
- **Config:** `security/dast/nuclei-config.yaml` (severity: `low,medium,high,critical`)
- **Report:** `reports/dast/nuclei-report.jsonl`
- **Status:** Baseline scan executed against `http://host.docker.internal:8888`
