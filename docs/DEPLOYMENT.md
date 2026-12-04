# CI and isolated staging

The GitHub workflow runs the Python and JavaScript tests, demo, static scan and syntax checks on Python 3.11 and 3.12. A staging job runs after both matrix jobs pass. It installs pinned dependencies into a fresh virtual environment, starts an isolated loopback WSGI application on the runner, initializes fictional data, runs a real HTTP end-to-end smoke test, and preserves a transcript and tested commit SHA as a downloadable workflow artifact.

**Scope:** This is an ephemeral, non-production deployment entirely inside the runner or local machine. It uses the Python reference WSGI server for reproducible verification; it is not designed or authorized for production traffic. It does not publish a URL, upload real records, or install anything on a user workstation. The server and disposable SQLite directory are removed at the end. The downloaded archive is a source delivery, not a production deployment.

From the repository root, after installing dependencies, run:

```sh
python -m scripts.staging_check
```

The smoke test verifies HTTP startup, unauthenticated rejection, authentication, five extracted suggestions, exact original source text, review, approval, successful reopen, and rejection of an attempted approved-record edit. It checks actual HTTP responses but does not emulate browser clicks. See the [local staging run](evidence/unit8/staging-smoke.txt), [local regression log](evidence/unit8/regressions.txt), and [raw evaluation](evidence/unit8/evaluation.json).

The November Alpha [push](https://github.com/rodriguezstahrjose-creator/it-shift-handoff/actions/runs/44207046545) and [pull-request](https://github.com/rodriguezstahrjose-creator/it-shift-handoff/actions/runs/44207055218) runs passed at commit `46992b3`. They did not contain the new staging job. For evidence on the final published revision, open **Actions**, select a run for that exact commit, confirm both quality jobs and **Staging deployment** succeeded, open the smoke step and capture screenshots of the run summary and smoke output. A local transcript is evidence of a local run and does not imply a hosted final branch run has occurred.
