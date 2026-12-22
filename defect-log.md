# Defect log

Two findings from the runs on 22 December 2026 against https://demo.mybahmni.org (redirects to https://demo.standard.mybahmni.in).

## HM-01: the demo admin account authenticates but cannot complete login

- Severity: Medium (blocks the admin user, not ordinary clinical users)
- Environment: Chrome headless, demo.standard.mybahmni.in, 22 December 2026
- Steps: open `bahmni/home/index.html#/login`, enter `admin` / `Admin123`, click Login.
- Expected: the login location step appears, as it does for `superman`.
- Actual: the login screen stays and shows **"Could not get provider for the current user."**
- Analysis: the credentials are accepted (the message is an authorisation/provider lookup failure, not a credential failure), but the admin user has no provider record, which Bahmni requires before it will start a session.
- Coverage: `tests/test_login.py::test_admin_account_cannot_complete_login` asserts the current behaviour so a change in the demo is noticed.

## HM-02: the create-patient route falls back to the search tab

- Severity: Medium (patient creation is unreachable from the UI on this demo)
- Steps: sign in as `superman`, choose login location `OPD-1` (and again with `Registration Desk`), open `bahmni/registration/index.html#/create`, or click **Create New** on the registration search tab.
- Expected: the create-patient form opens.
- Actual: the app stays on, or returns to, `#/search`; the visible fields remain ID, Name, Phone Number.
- Analysis: the registration app keeps routing back to search, so the create form is not reachable on this demo build. Reproduced with two different login locations, so it is not a location privilege.
- Coverage: `tests/test_registration.py::test_create_patient_route_falls_back_to_search` and `::test_create_new_control_is_present_and_enabled`.

## Environment note, not a defect
Repeated logins from one browser in quick succession occasionally leave the demo on a stale session, so the suite drops cookies and retries once, and gives each negative authentication case its own browser. That is demo session handling, not a product defect.
