#!/usr/bin/env bash
set -euo pipefail

site_dir="$1"
mkdir -- "$site_dir"
cp -R docs/. "$site_dir/"
python3 tools/render_report.py "$site_dir/report.html"

copy_report() {
    local project="$1"
    local artifact_dir="$2"
    local report="$artifact_dir/allure-report/index.html"

    test -s "$report"
    mkdir -p "$site_dir/reports/$project"
    cp "$report" "$site_dir/reports/$project/index.html"
}

copy_report playwright artifacts/playwright
copy_report python artifacts/selenium-python
copy_report selenium artifacts/selenium-java
