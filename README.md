# Hospital management system - QA suite

Manual test design for a hospital management system: patient registration, appointments, doctor schedules, medical records, billing and role-based access.

## What is in here

| File | Contents |
| --- | --- |
| [test-plan.md](test-plan.md) | Scope, environment, approach, risks, entry and exit criteria |
| [test-cases.md](test-cases.md) | 24 test cases across registration, appointments, records, billing and access control |
| [defect-log.md](defect-log.md) | Defect log, with the fields every entry must carry |

## How to use it

The cases are written against the modules a hospital system always has, with the exact field names left to the build under test. Execution is per release: run the smoke checklist first, then the cases for the modules that changed, then the full regression.

Priority order follows clinical risk, not screen order: a wrong patient record or a wrong invoice outranks a cosmetic issue every time.

## Notes

Medical data is personal data. Test data in this suite is fictional, and no real patient record is ever copied into a test case, a screenshot or a defect report.
