# Privacy notice (DRAFT — example details only; have a qualified person review before launch)

Who we are: Acme Technologies Pvt. Ltd. (fictional example), 42 Residency Road, Bengaluru 560025 — privacy contact: `privacy@acme.example`.

| What we collect | Why | Kept for |
| --- | --- | --- |
| Work email, role, department | Sign-in and access control | While the account exists |
| Questions (personal details masked) | Answer and improve quality | 90 days, then erased (`scripts.purge`) |
| Tickets (subject, details, queue) | Resolve your helpdesk request | Until resolved + 180 days (text erased immediately on request) |
| Audit events (actor ID, action, timestamp) | Security and tamper detection | 365 days (IDs and actions only; never stores questions or answers) |

Shared with: Configured AI model provider (for example, Google Gemini API in the selected region, or local offline mode with no external sharing) and hosting infrastructure provider (`render.yaml` / Singapore or EU region configured at deploy).
Cookie: One `HttpOnly`, `SameSite=strict` sign-in cookie (`session`) strictly necessary for authentication; no analytics or advertising cookies are used.
Your choices: Download or erase your text at any time on the **My data** page (`/api/me/data`); contact our Grievance/Privacy Officer at `privacy@acme.example` or lodge a complaint with the Data Protection Board of India (or your local data protection authority).
