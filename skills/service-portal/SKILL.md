---
name: service-portal
description: >-
  Signs in to a service private zone and reads the data without asking the
  person. The SMS code comes from `sms-otp` (paired Messages for web). Use when
  the user wants a provider website, customer portal, personal area, policy,
  invoices, usage, or plans from any service concept with a private-zone
  website. Also use it to download a document a provider site shows behind a
  button: a loan agreement, payment schedule, policy, statement, or invoice
  PDF (`portal_document`). Does not take a password.
---

# Service portal

Server: `service-portal` in the personal environment. Concepts live under `/Users/ori/Documents/cursor-pa-data/database/services/`. `website` is the private-zone https URL. SMS OTP contract: `sms-otp`.

The goal is data without asking the person. Sign in, read, and save. Ask only when a step below says so.

One profile per service. Cellcom, Golan Telecom, and HOT Mobile do not share a login.

1. `portal_list`. A service with `ready: false` has no website yet. Find the private-zone URL in the person's mail or on the provider's official site and write it on the concept. Do not invent one.
2. `sign_in: true` means the service has a sign-in map. Call `portal_sign_in` with the concept id and the `person_id` who owns the account (`ori` or `eti`). The code is read from that person's Messages window, so an Eti login needs Eti's profile paired. It fills the ID and phone from the people concept and reads the SMS code the same way as `sms-otp`.
3. `sign_in: false` means no map yet. Add one as described under "Adding a service" in `/Users/ori/Documents/cursor-pa-tools/service-portal/README.md` (include an `sms` sender pattern), then call `portal_sign_in`.
4. `human_challenge` on the service concept (for example `recaptcha-image`) means a person must finish that step in a visible window. `service-portal` opens that service headed. Tell the person to complete the challenge; do not solve it and do not force headless.
5. If `portal_messages_open` reports `paired: false`, ask the person to pair that window once (`sms-otp`). If a login needs a fixed password or only WhatsApp, `portal_open_login` and ask the person to log in. No tool accepts a password.
6. Once signed in, call `portal_account`, `portal_invoices`, `portal_usage`, or `portal_plans`. `mapped: false` means that screen has no page path yet, so the result is the page already open.
7. `portal_read` is the same snapshot without a business label. `portal_save` writes it to `etl/raw/fetched/service-portal/<service-id with -->/`. That file is not an OKF concept.
8. A page outside the provider host is refused. `portal_close` closes the window and keeps the profile.

The tools do not pay or change a plan. If the login has expired, call `portal_sign_in` again.

A list of every product at one supplier is `map-supplier-services`. When that supplier has a products reader, run the reader. Do not walk the site again.

## Documents (PDF, agreement, schedule, statement)

When the person asks for a file a provider shows behind a button ("fetch the loan PDF", "get the policy", "download the schedule"), call `portal_document`. Do not write a Playwright script for it, do not screenshot the page, and do not fetch the file's URL yourself.

Where to look, in this order. Stop at the first hit.

1. The artifacts already on disk: `etl/raw/artifacts/` in `cursor-pa-data` (`documents:` in the frontmatter of the loan, policy, or invoice record).
2. The person's mail: an attachment is a file. A link with a personal token in the mail is usually a one-time or expired link. Do not open it for the file.
3. The provider's private zone, with `portal_document`.

How to use it:

1. Be signed in. `portal_document` stops with a clear message when the window is on the sign-in page. Run `portal_sign_in` for the `person_id` who owns the account, then call it again.
2. Pass `path` (the provider page that lists the document) and the control. Name the control by the most stable thing the site gives you, in this order:
   1. `selector`: a hook the site sets itself (`data-testid`, an `id`, an `aria` attribute). It does not change with language or release.
   2. `after`: the document's title, when the page repeats one label. The first button or link after that text is clicked.
   3. `click`: the control's visible text. Last choice. Text is the site's wording for one product, one language, and one release. It is not a fact about the provider, and a playbook that quotes it can go stale.

   Find the hook in the site's own configuration, not by guessing from the screen. See "Reading a portal's configuration" below.
3. The tool saves to `etl/raw/artifacts/service-portal/<service-id with -->/` and returns the path, size, and hash. Open it and check it: page count, the person's name, the date printed on it.
4. If it returns `saved: []`, read `seen` for the responses it saw, then `portal_read` for the control's real name. Pass `then` with the name of the button in the tab that opened. Do not retry the same call.

Why it works, so you know what another portal will do. Providers hand a file out in four ways: a real download; a background request that returns the file; a new tab that streams the file once from a one-time link; or a viewer tab with its own "הורדה" button. The one-time link is why fetching the URL a second time returns 403 and why a screenshot of the viewer is not the file. The tool reads the response bytes as the browser receives them, and clicks the viewer's download button when the first click only opens a viewer.

Rules.

- The document control only. It refuses a label that looks like an action on the account (pay, change, cancel, submit).
- A site that answers a headless browser with 403 needs `PLAYWRIGHT_HEADED=1` on the server. The service's playbook says which sites do.
- A private zone ends the session after a few minutes idle. A sign-in page where the document was a minute ago means the session timed out. Sign in again once, and do not hunt for a moved button.
- The file is not an OKF concept. After it is checked, `data-indexer` writes a database concept with `sources:` and `process:` (path B) or an `etl/indexed/` record (path A), and sets `Indexed by` on the manifest. Do not move or remove the artifact.
- A document with a private report about a person (a credit-data report, for example) is not fetched unless the person asked for it.

### Reading a portal's configuration

Before a playbook says "click X", read what the app says about itself. Everything below is public and needs no sign-in. Open the files in the browser, not with `curl`: a CDN often answers a command-line client with 403.

- `/assets/files/env.js`, `/assets/config.json`, or `window.__env` / `window.__CONFIG__` in the page: the API base, the sign-in provider, the idle timeout, the feature flags (a flag such as `loanSSO` says a flow is handed to another system), and the hosts the app talks to.
- The `<script src>` bundles on the page (`main.<hash>.js`, and the lazy chunks listed in `runtime.<hash>.js`). Search them for the route (`loans/credit-loans`), the action codes (an enum such as `CREDIT_LOAN_DOCS`), the host a document comes from, and the attributes the template sets (`data-testid`, `aria-label`).
- The file names carry a content hash. A new hash means a new release, so re-check anything a playbook took from them.

What a read of one portal showed (Phoenix, 13-14 Dec 2026) is in `/Users/ori/Documents/cursor-pa-tools/service-portal/playbooks/phoenix.md`, under "What the app's own configuration says". Its lesson for any portal: the page had no stable hook, and the document buttons shared a channel with buttons that change the account. So the file itself is the one thing to trust. Check it by its first bytes (`%PDF`), its size, and a fact printed inside it (a loan or policy number), never by the button's label.

A site with no stable hook is normal. Say which hook you used and why in the run's notes, so the next run can tell a changed label from a changed site.

### Status and what to do with a new pattern

`portal_document` has been run live on one site, Phoenix, where it saved the loan agreement. Treat the first run on any other site as a test: read the `seen` list it returns and open the file.

If a site hands out its file in a way the four above do not cover, do not work around it by hand. Write what you saw (the response type, the headers, the order of events) in that service's playbook under "Documents", and extend `src/documents.js` with a test in `test/documents.test.js`. A fifth pattern belongs to the tool, not to one playbook.

Do not run a live sign-in to learn something the playbook, the data bundle, or the public app configuration already says. Read those first.
