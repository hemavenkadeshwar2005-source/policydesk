# Production readiness checklist

Mark each line pass, gap or not verified, with proof.

| Area | Question | Proof to show |
| --- | --- | --- |
| Security | Are access checks on the server and tested? | test output |
| AI safety | Do injection and misuse cases pass? | evaluation report |
| Privacy | Can a user export and erase data? | test output, demo |
| Scale | Load test against the target? | load test output |
| Reliability | What happens when the model is down? | drill |
| Recovery | When was a restore last timed? | backup output |
| Observability | Can one request be traced by id? | log lines |
| AI quality | Did the golden set pass today? | reports/eval.json |
| Cost | Budget, alert and price model? | pricing output |
| Delivery | Pipeline green and rollback rehearsed? | CI link, drill notes |
| Ownership | Runbook, contacts and known risks? | docs |

## Launch hygiene: legal and trust
Not legal advice. A qualified person must check what applies to your product and country.

| Item | PolicyDesk status |
| --- | --- |
| Privacy policy | **Draft / Gap**: Example draft filled in [privacy-policy-template.md](privacy-policy-template.md); needs legal review and in-app link before public launch |
| Terms of service | **Draft / Gap**: Example draft filled in [terms-template.md](terms-template.md); needs legal review and in-app link before public launch |
| Refund policy | **N/A for internal staff pilot / Gap for SaaS**: Covered as draft clause in `terms-template.md`; standalone refund page needed only when selling directly |
| Cookie policy | **Pass (in-app note) / Draft**: **My data** page states *"one sign-in cookie that is needed for the service. No tracking cookies"* (`web/src/App.tsx`); add to published privacy notice |
| Cookie consent banner | **N/A currently**: Only one strictly necessary `HttpOnly` auth cookie (`session`); add consent banner before enabling any analytics or marketing cookies |
| Consent on forms | **Pass (UI notice)**: Ask form warns not to enter personal details and notes answers come from documents (`web/src/App.tsx`) |
| Collect only needed data | **Pass**: Stores work email, role, department, PII-masked questions (`app/privacy.py`), and masked ticket text |
| Review third-party code and services | **Gap**: Dependencies pinned in `requirements.txt` and `web/package.json` (`dependabot.yml` configured); complete formal license/DPA review for Gemini/OpenAI & host before launch |
| No dark patterns | **Pass**: `Download my data` and `Erase my data` sit side by side on **My data**; agent ticket creation requires explicit confirm/cancel |
| No hidden fees | **N/A for internal tool / Gap for SaaS**: Pricing model kept in `docs/PRD.md` and `scripts/pricing.py`; publish exact plan prices before public checkout |
| No fake reviews | **Pass**: Zero testimonials or fake reviews in UI or docs |
| No unsupported claims | **Pass**: Ask UI explicitly states *"Answers are written by software from your documents and can be wrong. Check the source before acting."* |
| Alt text | **Pass / Verified by check**: Checked by `scripts/ui_check.py` (no unlabelled images in `web/src/App.tsx`) |
| Colour contrast | **Pass**: Contrast `>= 4.5:1` checked by `scripts/ui_check.py` and `tests/test_web.py` |
| Keyboard use | **Partial / Needs manual check**: Sign-in checked by `scripts/browser_check.py` and labelled inputs in `App.tsx`; verify full tab order across all tabs by hand |
| Business details | **Gap**: Footer currently says *"Demonstration product with fictional company data."*; replace with real legal name, address, and contact before public launch |
| Children's data | **N/A for staff tool (verify if public)**: Intended strictly for adult employees; obtain legal sign-off before any youth/public access |
| Unsubscribe link | **N/A currently**: Product sends no marketing emails; add one-click unsubscribe before any marketing mail |
| Licensed images and fonts | **Pass**: Uses custom `web/public/favicon.svg` and system fonts (no third-party stock media or unlicensed fonts) |
| Data deletion | **Pass**: Built on **My data** (`DELETE /api/me/data` in `app/api/privacy.py`, `app/retention.py`) and 90-day `scripts/purge.py` |

## Page quality (signs of an unfinished site)
| Sign | Rule |
| --- | --- |
| Default tab title, default icon, placeholder text, invented testimonials | Never release with these |
| Purple gradients, sparkle icons, glowing shapes, glass or bento cards, dot grids | Use only for a reason you can state |
| Same icon set, font and three-card layout as every template | Choose to fit the user's task |
| Emoji in headings, dashes everywhere, hover effects on everything, three price tiers by habit | Remove what does not help |
