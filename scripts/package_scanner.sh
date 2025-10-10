#!/bin/bash
set -e

echo "[+] Running security scan on Django project packages..."

# Detect dependency file
if [ -f "Pipfile.lock" ]; then
    DEP_FILE="Pipfile.lock"
elif [ -f "requirements.txt" ]; then
    DEP_FILE="requirements.txt"
else
    echo "[-] No dependency file found (requirements.txt or Pipfile.lock)"
    exit 1
fi

SAFE_LIST="secure_packages.txt"
SCAN_REPORT="scan_report.txt"

# Run pip-audit
pip-audit -r "$DEP_FILE" --progress-spinner off > "$SCAN_REPORT" || true

# Fail if vulnerabilities exist
if grep -q "Vulnerability" "$SCAN_REPORT"; then
    echo "[-] Vulnerabilities found. See $SCAN_REPORT"
    exit 1
else
    echo "[+] No vulnerabilities found. Building secure package list..."
fi

# Extract secure packages
if [ "$DEP_FILE" = "requirements.txt" ]; then
    grep -E '^[a-zA-Z0-9_\-]+' "$DEP_FILE" > "$SAFE_LIST"
else
    jq -r '.default | to_entries[] | "\(.key)==\(.value.version)"' "$DEP_FILE" > "$SAFE_LIST"
fi

# Only attempt upload if CI_JOB_TOKEN exists
if [ -n "$CI_JOB_TOKEN" ] && [ -n "$GITLAB_BASE_URL" ]; then
    TAG=$(git rev-parse --short HEAD)
    DATE=$(date +%Y-%m-%d)
    echo "[+] Uploading secure package list to GitLab Package Registry..."
    curl --header "PRIVATE-TOKEN: ${CI_JOB_TOKEN}" \
         --upload-file "$SAFE_LIST" \
         "${GITLAB_BASE_URL}/api/v4/projects/1/packages/generic/secure-registry/${TAG}-${DATE}/secure_packages.txt"
    echo "[+] Upload successful."
else
    echo "[!] CI_JOB_TOKEN or CI_SERVER_URL not found. Upload skipped (normal locally)."
fi  
