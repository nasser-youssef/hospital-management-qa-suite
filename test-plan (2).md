# Test plan - hospital management system

## 1. Objective

Confirm that staff can register a patient, book and move an appointment, record a visit, bill it and see the right data in the right role, without losing or mixing up a patient record.

## 2. Scope

In scope:

- Patient registration and search, including duplicate detection
- Appointment booking, rescheduling, cancellation and waiting list
- Doctor schedules and slot availability
- Medical records: visit notes, diagnoses, prescriptions, attachments
- Billing: invoices, payments, insurance share, refunds
- Access control: receptionist, nurse, doctor, lab, billing, administrator
- Reports: daily appointments, revenue, outstanding invoices

Out of scope: clinical decision support, integrations with external labs and insurers, medical device interfaces, performance under load.

## 3. Environment

- Environments: staging with anonymised data, plus a training environment for destructive cases
- Browsers: Chrome and Edge, desktop
- Roles: one test account per role, so a permission case never depends on a shared login
- Data: fictional patients with clearly fake names and identifiers

## 4. Approach

Risk-based and role-based. Each module is tested once per role that can reach it, because in this kind of system the dangerous defect is usually a permission one: the right screen showing the wrong patient's data.

Every case that touches a record checks the database as well as the screen, so a save that silently fails is caught.

## 5. Entry and exit criteria

Entry: build deployed to staging, test accounts for every role active, appointment slots seeded.

Exit: all cases executed, no open critical defect in records or billing, every role checked against its permission matrix.

## 6. Risks

- Test data drift: appointments and invoices created by other testers change availability mid-run.
- Time zones and daylight saving affect slot generation and invoice dates.
- Seeded roles may not match the real permission matrix; the matrix in the build is the source of truth and any mismatch is logged as a defect.

## 7. Deliverables

`test-cases.md`, `defect-log.md`, a per-release execution summary in the release ticket.
