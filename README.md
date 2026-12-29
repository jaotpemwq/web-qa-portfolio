# Web QA Portfolio — Python Docs & NBP API

![Automated QA Suite](https://github.com/jaotpemwq/web-qa-portfolio/actions/workflows/tests.yml/badge.svg)
![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-automated-0A9EDC?logo=pytest&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-UI%20tests-2EAD33?logo=playwright&logoColor=white)
![Postman](https://img.shields.io/badge/Postman-API%20collection-FF6C37?logo=postman&logoColor=white)

A structured QA automation and manual testing repository covering **read-only UI testing** (`docs.python.org/3/`), **REST API testing** (public NBP API), and **CI execution** via GitHub Actions.

## Test Coverage

| Layer | Target | Tooling | What Is Covered |
| :--- | :--- | :--- | :--- |
| **Manual QA** | `docs.python.org/3/` | Markdown | Navigation, search, version switcher, mobile check ([test cases](docs/test_cases.md), [bug template](docs/bug_reports.md)) |
| **UI Automation** | `docs.python.org/3/` | Playwright + pytest (POM) | Console error checks, parametrized search, empty results, mobile overflow (`390×844`) |
| **API Automation** | `api.nbp.pl` | pytest + `requests` | Schema & type checks, response time (`<5s`), `200`, `400`, and `404` status codes |
| **API Collection** | `api.nbp.pl` | Postman | Importable v2.1 collection with JavaScript test assertions |

## Quick Start

```bash
git clone https://github.com/jaotpemwq/web-qa-portfolio.git
cd web-qa-portfolio
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
pytest
```

After execution, open `reports/report.html` to view the self-contained HTML test report.

## Sample Results

### Automated HTML Report (`pytest-html`)
![Pytest HTML Report](docs/images/pytest-report.png)

### Postman Collection Run
![Postman Run](docs/images/postman-run.png)
