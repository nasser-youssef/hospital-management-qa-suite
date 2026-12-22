# Test cases

Executed means the case is automated in `tests/` and passed on 22 December 2026 against the live demo. Designed means written but deliberately not run against the shared demo.

| ID | Area | Case | Type | Status |
| --- | --- | --- | --- | --- |
| HM-TC-01 | Login | Login page shows username, password and the Login button | Positive | Executed |
| HM-TC-02 | Login | Wrong password does not reach the location step | Negative | Executed |
| HM-TC-03 | Login | Every configured login location is offered in the dropdown | Positive | Executed |
| HM-TC-04 | Login | Valid credentials reach the dashboard | Positive | Executed |
| HM-TC-05 | Login | An account without a provider record cannot finish login | Negative | Executed |
| HM-TC-06 | Dashboard | The expected module tiles are present | Positive | Executed |
| HM-TC-07 | Dashboard | Every tile points at a module URL | Positive | Executed |
| HM-TC-08 | Dashboard | The Registration tile opens the registration app | Positive | Executed |
| HM-TC-09 | Registration | The search tab exposes ID, name and phone fields | Positive | Executed |
| HM-TC-10 | Registration | An unknown identifier returns no patient rows | Negative | Executed |
| HM-TC-11 | Registration | The Create New control is present and enabled | Positive | Executed |
| HM-TC-12 | Registration | The create-patient route falls back to search (HM-02) | Known issue | Executed |
| HM-TC-13 | Reports | The report list loads with run controls | Positive | Executed |
| HM-TC-14 | Reports | Output formats include CSV and PDF | Positive | Executed |
| HM-TC-15 | Administration | The admin dashboard shows its support tools | Positive | Executed |
| HM-TC-16 | Bed management | The admission board shows its columns | Positive | Executed |
| HM-TC-17 | Bed management | The patient lookup box exists | Positive | Executed |
| HM-TC-18 | Registration | Create a patient with valid demographics and find it by identifier | Positive | Designed |
| HM-TC-19 | Registration | Creating a patient with an empty required field is blocked | Negative | Designed |
| HM-TC-20 | Clinical | Start a consultation from the Clinical module and record vitals | Positive | Designed |
| HM-TC-21 | Orders | Place a lab order and see it in the orders list | Positive | Designed |
| HM-TC-22 | Operation theatre | Open the OT scheduling board and read the day's list | Positive | Designed |
| HM-TC-23 | Appointments | Book an appointment slot and find it in the schedule | Positive | Designed |
| HM-TC-24 | Documents | Upload a patient document and confirm it is listed | Positive | Designed |

17 executed, 17 passed, 0 failed. 7 designed and not run, each because it writes clinical or patient data into a shared public demo.
