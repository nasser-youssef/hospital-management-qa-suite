# Test cases - hospital management system

24 cases. Preconditions name the role, because access control is half of what this system does.

| ID | Module | Title | Role | Steps | Expected | P |
| --- | --- | --- | --- | --- | --- | --- |
| HM-01 | Registration | Register a new patient | Receptionist | Fill the mandatory fields, save | Patient created, national id unique, record opens | H |
| HM-02 | Registration | Mandatory field missing | Receptionist | Save with the national id empty | Field-level error, nothing saved | H |
| HM-03 | Registration | Duplicate patient | Receptionist | Register the same national id twice | Warning shown, second record blocked or merged by rule | H |
| HM-04 | Registration | Search by partial name | Receptionist | Search the first three letters of a surname | All matching patients listed | M |
| HM-05 | Registration | Search by phone | Receptionist | Search a phone number with spaces and without | Same patient found both ways | M |
| HM-06 | Appointments | Book an available slot | Receptionist | Pick a doctor, date and free slot, save | Appointment created, slot removed from availability | H |
| HM-07 | Appointments | Double booking | Receptionist | Book the same doctor slot twice in two sessions | Second attempt refused | H |
| HM-08 | Appointments | Reschedule | Receptionist | Move an appointment to another slot | Old slot freed, new slot taken, patient notified | H |
| HM-09 | Appointments | Cancel | Receptionist | Cancel an appointment | Status cancelled, slot freed, audit line written | M |
| HM-10 | Appointments | Past date | Receptionist | Try to book yesterday | Refused with a clear message | M |
| HM-11 | Schedules | Doctor leave | Administrator | Mark a doctor on leave for a day with bookings | Existing appointments listed for action, no new slot offered | H |
| HM-12 | Schedules | Slot generation across DST | Administrator | Generate slots for the changeover day | Slots start and end at the intended local time, no duplicate hour | M |
| HM-13 | Records | Record a visit | Doctor | Open the appointment, add notes, diagnosis, prescription, save | Record saved against the right patient and appointment | H |
| HM-14 | Records | Record read by another doctor | Doctor | Open a patient treated by a colleague | Record visible per the sharing rule, nothing else | H |
| HM-15 | Records | Attachment upload | Doctor | Attach a PDF to a visit | File stored, opens, size limit enforced | M |
| HM-16 | Records | Concurrent edit | Doctor | Two sessions edit the same record | Second save warns about the newer version, no silent overwrite | H |
| HM-17 | Billing | Invoice from a visit | Billing | Generate an invoice from a completed visit | Lines match the services recorded, totals correct | H |
| HM-18 | Billing | Insurance share | Billing | Apply an insurance plan with a percentage cover | Patient share and insurer share add to the total | H |
| HM-19 | Billing | Partial payment | Billing | Pay part of an invoice | Balance correct, status partially paid | H |
| HM-20 | Billing | Refund | Billing | Refund a paid invoice | Refund recorded, status updated, audit line written | M |
| HM-21 | Access | Receptionist opens clinical notes | Receptionist | Navigate directly to a record URL | Access denied, attempt logged | H |
| HM-22 | Access | Nurse cannot bill | Nurse | Open the billing module | Module not offered and the URL refused | H |
| HM-23 | Access | Deactivated user | Administrator | Deactivate a user with an open session | Session ends, next action refused | H |
| HM-24 | Reports | Daily appointment report | Administrator | Run the report for today | Counts match the appointments in the system for that day | M |
