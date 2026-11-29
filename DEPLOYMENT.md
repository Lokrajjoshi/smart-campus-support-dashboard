# Local Run and Streamlit Deployment

## Check the project locally

Use Python 3.11. From the project folder in Windows Command Prompt:

```bat
python -m venv .venv
.venv\Scripts\activate
python --version
pip install -r requirements.txt
python -m pytest -q
python -m streamlit run app.py
```

Confirm that Python reports 3.11.x. In the browser, open each of the six pages. For the workflow demonstration, submit a non-identifying example, copy its case ID, open Request Explorer, look up the ID, move it to In Progress, then resolve it with a short resolution note.

## Deploy to Streamlit Community Cloud

Community Cloud deploys from a GitHub repository. After checking the project locally, push the contents of this project folder to the repository root. Do not upload `.venv`, Python cache folders, or a local `data/campus_support.db` file. The app creates the local database and synthetic sample records on its first run. `.gitignore` prevents a new database from being added, but if a database was already tracked by Git, remove it from repository tracking before deployment (for example, `git rm --cached data/campus_support.db`); this keeps the local file in place while staging its removal from Git.

1. Open [Streamlit Community Cloud](https://share.streamlit.io/) and choose **Create app**.
2. Select the project GitHub repository and the `main` branch.
3. Set the app file path to `app.py`.
4. In **Advanced settings**, select Python 3.11.
5. Deploy, wait for the build to finish, then test all six pages and the non-identifying request workflow.
6. Record the generated app URL for the project submission.

The deployed app is a public academic demonstration. It has no staff sign-in, is not connected to university support systems, and uses local SQLite storage, which Community Cloud does not guarantee to persist. Use synthetic/example inputs only; do not submit real requests or personal/confidential data. A real service would need university approval, durable managed storage, and authenticated access controls.
