#!/usr/bin/env bash
set -euo pipefail

site_dir="$1"
previous_site="$2"
export ALLURE_NO_ANALYTICS=true

mkdir -- "$site_dir"
cp -R docs/. "$site_dir/"
python3 tools/render_report.py "$site_dir/report.html"

build_report() {
    local project="$1"
    local results="$2/allure-results"
    local previous_history="$previous_site/reports/$project/history"

    compgen -G "$results/*-result.json" > /dev/null
    if [[ -d "$previous_history" ]]; then
        mkdir -p "$results/history"
        cp -R "$previous_history/." "$results/history/"
    fi

    python3 - "$results/executor.json" <<'PY'
import json
import os
from pathlib import Path
import sys

run_number = int(os.environ["GITHUB_RUN_NUMBER"])
run_url = (
    f'{os.environ["GITHUB_SERVER_URL"]}/{os.environ["GITHUB_REPOSITORY"]}'
    f'/actions/runs/{os.environ["GITHUB_RUN_ID"]}'
)
Path(sys.argv[1]).write_text(json.dumps({
    "name": "GitHub Actions",
    "type": "github",
    "buildOrder": run_number,
    "buildName": f"CI run #{run_number}",
    "buildUrl": run_url,
    "reportName": f"CI run #{run_number}",
}), encoding="utf-8")
PY
    npx --yes allure-commandline@2.38.1 generate -o "$site_dir/reports/$project" "$results"
}

build_report playwright artifacts/playwright
build_report python artifacts/selenium-python
build_report selenium artifacts/selenium-java
