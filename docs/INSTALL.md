# Installation and troubleshooting

Requirements: Python 3.11 or newer; a modern browser; internet access for initial dependency installation. Normal operation is local. Extract the entire ZIP, including its subdirectories.

| Platform | Launcher |
| --- | --- |
| macOS | In Terminal, switch to the extracted folder and run `bash Start_Handoff.command`. |
| Windows | Double-click `Start_Handoff.bat` or run it from Command Prompt. Install Python 3.11+ first if needed. |

Review the local terminal for the generated demo password and keep the terminal open. Go to http://127.0.0.1:5055 and sign in as `technician`. Stop with Ctrl+C. Reopening preserves the local database and password.

## Manual setup

From the project folder (macOS or Linux):

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m handoff init
.venv/bin/python -m handoff run
```

For Windows, run `py -3 -m venv .venv` and use `.venv\Scripts\python.exe` in place of `.venv/bin/python`. If port 5055 is in use, add `--port 5056` to the run command and navigate to port 5056. The SQLite database lives in `instance/handoff.sqlite` by default and is not distributed. To isolate a demo, set `HANDOFF_DATABASE` to a new path before init and keep it set for run. Do not delete or reset an existing database to troubleshoot installation.
