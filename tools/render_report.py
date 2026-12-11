"""Render test names, outcomes and durations from local JUnit reports."""

import argparse
from datetime import datetime, timezone
from html import escape
from pathlib import Path
from xml.etree import ElementTree


def read_cases(suite, paths):
    if not paths:
        raise FileNotFoundError(f"No JUnit report for {suite}")
    for path in paths:
        for case in ElementTree.parse(path).getroot().iter("testcase"):
            if case.find("failure") is not None or case.find("error") is not None:
                result = "Failed"
            elif case.find("skipped") is not None:
                result = "Skipped"
            else:
                result = "Passed"
            yield suite, case.attrib["name"], result, float(case.attrib.get("time", "0"))


def main(output):
    cases = [
        *read_cases("Playwright", [Path("artifacts/playwright/test-results/junit-results.xml")]),
        *read_cases("Python", [Path("artifacts/selenium-python/test-results/junit-results.xml")]),
        *read_cases("Selenium", sorted(Path("artifacts/selenium-java/test-results/test").glob("TEST-*.xml"))),
    ]
    if {case[0] for case in cases} != {"Python", "Selenium", "Playwright"}:
        raise ValueError("All three suites must record at least one test")
    passed = sum(result == "Passed" for _, _, result, _ in cases)
    failed = sum(result == "Failed" for _, _, result, _ in cases)
    skipped = len(cases) - passed - failed
    rows = "\n".join(
        f"<tr><td>{escape(suite)}</td><th scope='row'>{escape(name)}</th>"
        f"<td>{result}</td><td>{duration:.3f} s</td></tr>"
        for suite, name, result, duration in cases
    )
    date = datetime.now(timezone.utc).date().isoformat()
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(
        f"""<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>QA Automation Showcase · Test report</title>
<style>
  body {{ font: 1rem/1.5 system-ui, sans-serif; color: #17212b; margin: 3rem auto;
    max-width: 54rem; padding: 0 1rem; }}
  h1 {{ letter-spacing: -.03em; }}
  table {{ width: 100%; border-collapse: collapse; }}
  th, td {{ text-align: left; padding: .65rem; border-bottom: 1px solid #cbd5e1; }}
  thead {{ background: #edf2f7; }}
  nav {{ display: flex; gap: 1rem; flex-wrap: wrap; }}
</style>
<main>
  <h1>QA Automation Showcase</h1>
  <nav aria-label="Project documentation">
    <a href="index.html">Framework overview</a>
    <a href="https://github.com/rumatto/qa-automation-showcase/blob/main/python/README.md">Python</a>
    <a href="https://github.com/rumatto/qa-automation-showcase/blob/main/selenium/README.md">Selenium</a>
    <a href="https://github.com/rumatto/qa-automation-showcase/blob/main/playwright/README.md">Playwright</a>
  </nav>
  <p>Docker test run · <time datetime="{date}">{date}</time> UTC</p>
  <p>{len(cases)} tests · {passed} passed · {failed} failed · {skipped} skipped</p>
  <p>The Playwright retry demo deliberately fails its first attempt and passes on retry.</p>
  <table>
    <caption>Demo portal test results</caption>
    <thead><tr><th scope="col">Suite</th><th scope="col">Test</th>
      <th scope="col">Result</th><th scope="col">Duration</th></tr></thead>
    <tbody>
{rows}
    </tbody>
  </table>
</main>
</html>
""",
        encoding="utf-8",
    )
    print(f"{len(cases)} tests, {passed} passed, {failed} failed, {skipped} skipped")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, nargs="?", default=Path("docs/report.html"))
    main(parser.parse_args().output)
