# IT Shift Handoff

**CMSC 495 Unit 8 final portfolio** · Jose Rodriguez-Stahr · v1.0.0

Shift Handoff helps a technician turn fictional shift notes into a short handoff the next technician can verify and use. The local TextRank worker selects original sentences; the reviewer confirms the sources, categorizes the items, adds missing details, and explicitly approves the record. The original notes and approved snapshots stay intact.

This release is a **loopback-only training demonstration**. Use fictional data only. It is not a production service, does not integrate with Navy systems, and does not claim operational readiness or independent second-person approval.

## Run and try it

1. Install Python 3.11 or newer. The first installation downloads pinned Python dependencies.
2. Extract the release. On Mac, run `bash Start_Handoff.command` from the extracted folder. On Windows, run `Start_Handoff.bat`.
3. Open `http://127.0.0.1:5055` in your browser. Sign in as `technician` using the generated local password printed on the first initialization. Keep that password private; relaunch does not reset it.
4. Select **Fictional demo · Evening handoff**, generate five sentences, and open **View source**. Categorize the review, add missing details, save, check both confirmations, and approve.
5. Reopen the approved handoff from **Saved drafts & handoffs**. The approved snapshot cannot be edited. If generation fails, use **Start a manual draft** and read the original notes.

See the [installation guide](docs/INSTALL.md) for manual setup, [user guide](docs/USER_GUIDE.md) for the full demo, and [API contract](docs/API.md) for request and response details.

## Implementation and validation

| Area | Implementation or evidence |
| --- | --- |
| Architecture | [Flask routes, service rules, SQLite repository, and local TextRank worker](docs/ARCHITECTURE.md) |
| AI evaluation | Ten held-out fictional cases: five selections captured 24/30 marked items (80.0%); three captured 16/30 (53.3%). These are not production metrics. |
| Regression | 58 Python tests and 92% measured coverage in the portfolio rerun. The coverage run excludes execution in the separate ranking process. |
| Benchmark | Three local 10,000-character, 200-sentence TextRank requests took about 0.31–0.35 seconds in the release rerun. This excludes real browser and network time and does not measure concurrent production load. |
| Review | Shalom Olukunle recommended checking the source revision after ranking. The save now checks the revision in the same transaction as draft and audit persistence; competing-writer regression tests cover that behavior. See [notes](docs/TECHNICAL_DEBT.md). |
| CI and staging | [Verification and deployment guide](docs/DEPLOYMENT.md), [workflow](.github/workflows/tests.yml), and [Unit 8 evidence](docs/evidence/unit8/). |

**Contribution:** Jose Rodriguez-Stahr was the sole project member, responsible for design, implementation, interface, testing, and documentation. Shalom Olukunle provided independent Unit 5 Alpha feedback; he was not a team member. Development and verification used Codex assistance as documented in the project history.

See the [Alpha history](docs/ALPHA_HISTORY.md) for prior milestones. Older results, links and scope statements in that file are historical; use the Unit 8 evidence for this portfolio.
