---
name: speedy
description: >-
  Queues an Israeli customer-service hold-wait through Speedy AI. Use when a
  task needs a phone call to an Israeli company or government call center and
  waiting on hold would block the person. Speedy dials, navigates the IVR, and
  rings the person when a human answers. Does not speak on the call.
---

# Speedy

Server: `speedy` in Ori's personal environment. Product: [Speedy AI](https://www.speedyai.co.il/). Concept: `services/communication/speedy`.

Speedy rings from `077-309-2591`. Default person: `people/family/nuclear-family/ori` (`054-3114420`).

## When to use

Use Speedy when the task needs a live Israeli customer-service call and hold time is the blocker. Prefer mail, WhatsApp, or `service-portal` when those already close the task.

## Flow

1. Open the OKF service or task concept. Take the company name Speedy will recognize (Hebrew brand as on Speedy, for example `סלקום`, `בזק`, `משרד הפנים`). Do not invent a company.
2. Draft a specific Hebrew `reason`: topic first, then customer / policy / account numbers from OKF when known. No card numbers, passwords, or OTPs.
3. Ask the person whether they can answer the phone soon. If not, set `schedule` to a local ISO datetime when they can, or stop.
4. Call `speedy_queue_call` without `confirm` and show the preview (company, reason, phone, callback).
5. After they agree, call `speedy_queue_call` again with the same arguments and `confirm: true`.
6. Tell them immediately: answer `077-309-2591` and stay near the phone.
7. Poll `speedy_status` while Speedy is calling, navigating, waiting, or connecting. Write the outcome back on the task when the call finishes or fails.
8. `speedy_cancel` only when they ask to stop and the UI still shows a cancel control.

The agent does not join the call and does not pretend the request is done until the person reports what the representative said.
