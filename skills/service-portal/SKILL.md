---
name: service-portal
description: >-
  Signs in to a service private zone and reads the data without asking the
  person. The SMS code comes from the paired Messages for web window. Use when
  the user wants a provider website, customer portal, personal area, policy,
  invoices, usage, or plans from any service concept with a private-zone
  website. Does not take a password.
---

# Service portal

Server: `service-portal` in the personal environment. Concepts live under `/Users/ori/Documents/cursor-pa-data/services/`. `website` is the private-zone https URL.

The goal is data without asking the person. Sign in, read, and save. Ask only when a step below says so.

One profile per service. Cellcom, Golan Telecom, and HOT Mobile do not share a login.

1. `portal_list`. A service with `ready: false` has no website yet. Find the private-zone URL in the person's mail or on the provider's official site and write it on the concept. Do not invent one.
2. `sign_in: true` means the service has a sign-in map. Call `portal_sign_in` with the concept id. It fills the ID and phone from the people concept, reads the SMS code from the Messages for web window, and types it.
3. `sign_in: false` means no map yet. Add one as described under "Adding a service" in `/Users/ori/Documents/cursor-pa-tools/service-portal/README.md`, then call `portal_sign_in`.
4. If `portal_messages_open` reports `paired: false`, ask the person to pair that window once. If a login needs a fixed password or only WhatsApp, `portal_open_login` and ask the person to log in. No tool accepts a password.
5. Once signed in, call `portal_account`, `portal_invoices`, `portal_usage`, or `portal_plans`. `mapped: false` means that screen has no page path yet, so the result is the page already open.
6. `portal_read` is the same snapshot without a business label. `portal_save` writes it to `raw/service-portal/`. That file is not an OKF concept.
7. A page outside the provider host is refused. `portal_close` closes the window and keeps the profile.

The tools do not pay or change a plan. If the login has expired, call `portal_sign_in` again.

A list of every product at one supplier is `map-supplier-services`. When that supplier has a products reader, run the reader. Do not walk the site again.
