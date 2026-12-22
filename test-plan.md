# Test plan: Bahmni hospital management demo

## Objective
Verify that the core hospital workflows a new user meets first, sign in, choose a location, reach a module, find a patient, read a report, work in the admission board, are present and behave as expected on the public Bahmni demo.

## Scope
In scope: authentication, login location, module dashboard, patient search, report listing, administration tools, bed management board.
Out of scope: clinical data entry (orders, diagnoses, operation theatre, radiology), billing, appointment scheduling, integrations (AtomFeed), performance and security testing.

## Target
- URL: https://demo.mybahmni.org (redirects to https://demo.standard.mybahmni.in)
- Account: superman / Admin123, public demo credentials
- Login location: OPD-1

## Approach
- Selenium WebDriver with Chrome headless, pytest, one page object per module.
- Positive journeys share one logged-in browser because the demo gets sticky about repeated logins; negative authentication cases get a fresh browser each.
- Assertions are on user-visible state: URL, field presence, row counts, text on the page.

## Entry and exit criteria
Entry: the demo responds and the demo account signs in.
Exit: every automated case executed, failures analysed, defects written up in `defect-log.md`.

## Risks
- Shared public demo: data changes under the suite, and the demo is rebuilt periodically.
- Cloudflare or maintenance windows can make the demo unreachable; that is an environment failure, not a product failure, and is reported as such.
- Bahmni is an Angular application with hash routing; page objects target stable element ids where they exist and visible text where they do not.
