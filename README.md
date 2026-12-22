# Hospital management QA suite: Bahmni

![Python](https://img.shields.io/badge/Python-0D1117?style=flat-square&logo=python&logoColor=00E5FF) ![Selenium](https://img.shields.io/badge/Selenium_WebDriver-0D1117?style=flat-square&logo=selenium&logoColor=00E5FF) ![pytest](https://img.shields.io/badge/pytest-0D1117?style=flat-square&logo=pytest&logoColor=00E5FF) ![tests](https://img.shields.io/badge/tests-17%2F17_passed-0D1117?style=flat-square&logoColor=00E5FF) ![target](https://img.shields.io/badge/target-live_Bahmni_demo-0D1117?style=flat-square)

A Selenium and pytest suite that runs against a **real, live hospital information system**: the public Bahmni demo. Not a mock, not a recorded script.

- Target: `https://demo.mybahmni.org` (the demo redirects to `https://demo.standard.mybahmni.in`, Bahmni's standard distribution)
- Demo account: `superman` / `Admin123` (public demo credentials, published by the Bahmni project)
- Login location used by the suite: `OPD-1`
- Last full run: 22 December 2026, from this machine, against the live demo

## What the suite covers

Bahmni is a hospital system built on OpenMRS. The suite walks the parts a QA engineer would own on day one:

| Area | What is asserted | Tests |
| --- | --- | --- |
| Login | the form renders, a wrong password is rejected, every configured login location is offered, a valid login reaches the dashboard, an account without a provider record is refused | 5 |
| Dashboard | the module tiles exist, each one points at a real module URL, the Registration tile opens the registration app | 3 |
| Registration | the three patient lookup fields exist, an unknown identifier returns no patient rows, the create-patient control is present, the create route falls back to search (documented in `defect-log.md`) | 4 |
| Reports | the report list loads with run controls, the output formats include CSV and PDF | 2 |
| Administration | the admin dashboard shows its support tools (CSV upload, CSV export, audit log, order sets, beds) | 1 |
| Bed management | the admission board shows its columns, the patient lookup box exists | 2 |

**17 tests, 17 executed, 17 passed.** Two runs, because the demo is sticky about repeated logins from one browser: `tests/test_login.py` gets a fresh browser per test (5 passed in 59.81s), the journey tests share one logged-in browser (12 passed in 97.59s).

## Structure

```
pages/            page objects, one per module
  base_page.py            waits, clicks, text reads
  login_page.py           credentials plus the mandatory login-location step
  dashboard_page.py       module tiles
  registration_page.py    patient search and the create control
  reports_page.py         report list and run controls
  admin_page.py           admin tools
  bed_management_page.py  admission board
tests/
  conftest.py             driver, login and dashboard fixtures
  test_login.py           authentication
  test_dashboard.py       module launch pad
  test_registration.py    patient search
  test_reports.py         reporting
  test_admin.py           administration
  test_bed_management.py  bed board
```

## Run it

```bash
pip install -r requirements.txt
pytest tests/test_login.py -q
pytest tests/test_dashboard.py tests/test_registration.py tests/test_reports.py \
       tests/test_admin.py tests/test_bed_management.py -q
```

Override the target or the account with environment variables: `BAHMNI_URL`, `BAHMNI_USER`, `BAHMNI_PASS`, `BAHMNI_LOCATION`.

## What this suite does not claim

- **Patient creation is not exercised.** The demo's create-patient route (`registration/index.html#/create`) falls back to `#/search` for both the `OPD-1` and `Registration Desk` login locations, so the suite asserts the control exists instead of driving the form. See `defect-log.md`, HM-02.
- **No clinical writes.** Orders, operation theatre, radiology upload and appointment scheduling are listed in `test-cases.md` as designed, not executed: they create real records in a shared demo, and the suite does not touch them.
- **The demo resets.** Bahmni's public demo is rebuilt periodically, so a run weeks later can differ from the numbers above. The date of the run is part of the result.
- **No invented numbers.** Everything in this README comes from a run on this machine on the date shown.
