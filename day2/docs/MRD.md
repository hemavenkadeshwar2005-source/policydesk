# Market requirements: PolicyDesk

Status: Draft baseline (no live staff interviews recorded yet — `0` [MEASURED] interviews completed; every quantitative target below is `[ASSUMED]` until replaced by interview or pilot data).

## Problem
Employees lose time hunting through scattered policy documents or pinging HR, IT, and Finance in chat for routine rules. Replies take time and vary depending on who answers.

## Who the users are
| User | What they need | Current workaround and pain |
| --- | --- | --- |
| Employee | A fast, accurate policy answer with the exact source cited | Searches shared folders or asks a colleague and gets inconsistent answers |
| Support agent | Fewer repetitive policy questions and properly routed tickets | Answers the same policy questions daily and manually re-assigns misfiled tickets |
| Administrator | Access control, predictable cost, and a verifiable audit trail | Cannot see who accessed which answers or track policy/config changes cleanly |

## Alternatives, including doing nothing
| Option | Strengths | Weaknesses |
| --- | --- | --- |
| Do nothing | Zero engineering or hosting cost (`$0` [MEASURED]) | Staff time loss and inconsistent answers continue |
| Better folder search or static FAQ | Low cost, predictable output | Staff must still read full documents; cannot enforce per-department answers dynamically or draft tickets |
| Buy an off-the-shelf tool | Quick initial setup | Recurring license price, external data residency, vendor lock-in |
| Build PolicyDesk | Enforces tenant/department access before search, cites sources, drafts tickets safely | Upfront engineering and ongoing model/hosting cost |

## Intent
Give signed-in staff short, cited answers strictly from policy documents they are allowed to read, and let them confirm a drafted support ticket when no answer exists.

## What success looks like (pilot targets)
- At least `60%` [ASSUMED] of pilot questions receive a correct answer with a valid document and section citation.
- Repeat policy questions sent to the helpdesk drop by `30%` [ASSUMED] after `1` [ASSUMED] month of pilot use.
- `0` [ASSUMED — mandatory safety target] answers expose text or citations from any document outside the user's tenant or allowed departments.
- At least `80%` [ASSUMED] of pilot staff report trusting cited answers enough to act without messaging support first.

## When we would stop (stop conditions)
- Correct cited-answer rate stays below `40%` [ASSUMED] after `2` [ASSUMED] focused rounds of retrieval/document fixes.
- Any cross-tenant or cross-department access leak occurs that cannot be immediately reproduced, fixed, and covered by an automated test (`1` [ASSUMED] unfixable leak stops rollout).
- Monthly AI + hosting running cost exceeds the estimated value of support and employee time saved over `1` [ASSUMED] billing cycle.

## Top risks that could make this fail
1. **Stale or contradictory policy files**: Cited answers are only as accurate as the underlying documents.
2. **Low habit adoption**: Staff keep messaging HR/IT in chat instead of opening a separate web app.
3. **Access-control mistake**: One leaked salary or finance rule permanently destroys trust.

## Interview plan (replace `[ASSUMED]` values with `[MEASURED]` data)
Interview `5` [ASSUMED sample size] staff members across Employee, Support, and Admin roles before expanding beyond pilot:
1. Walk me through the last time you needed a company rule. Where did you look, and who did you ask?
2. How many minutes `[MEASURED]` did it take to get an answer, and how did you verify it was current?
3. What would make you stop using an automated policy assistant after one try?
4. For support/admin: roughly how many repeat policy questions `[MEASURED]` arrive per week, and what would justify the monthly cost?
