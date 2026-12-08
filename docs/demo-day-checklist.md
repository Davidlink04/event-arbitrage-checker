# Demo-day checklist (Dec 8, 2026)

Tick these off in order. Items marked **(each person)** must be done by every teammate on their
own GitHub account.

## Tonight
1. **One person creates the team repo.** github.com/velthuis/derivatives-app-template →
   *Use this template → Create a new repository* (e.g. `event-arbitrage-checker`). Public is easiest;
   if private, add `velthuis` as a collaborator. Settings → Collaborators: invite teammates.
2. **Upload this project.** The template already has the hidden folders (`.github`, `.agents`,
   `.devcontainer`) and `pytest.ini`. On the new repo: *Add file → Upload files*, drag in
   `app.py`, `pricing.py`, `README.md`, `AGENTS.md`, `AI_LOG.md`, `PLAN.md`, the `tests` folder
   and the `docs` folder, then commit to `main`. Replace the files when asked. This commit is under
   that person's account.
3. **Own commit (each person).** Each teammate edits something real under their own login:
   their row in the README's Team contributions table, a section of the README they can explain,
   or a row in AI_LOG.md describing how they checked a number by hand. Edit the file on github.com
   (pencil icon) → *Commit changes*. Then check *Commits*: your username must appear.
4. **Check the tests.** The green check next to the latest commit (Actions tab) means `pytest`
   passed on GitHub. Or open a Codespace (at home) and run `pytest`: 32 passed.
5. **Deploy.** share.streamlit.io → sign in with GitHub → *Create app* → repo, branch `main`,
   file `app.py` → *Deploy*. Paste the link into the README's **Live app** line.
6. **Critic (new chat).** In the Codespace: Copilot Chat → **+** → pick `critic` → "Review
   pricing.py, app.py and the tests. Try to make the numbers wrong. Do not edit any file."
   Log every finding in AI_LOG.md section 2 with the commit it reviewed. Check each one
   yourselves; fix the real ones (one fix + one test at a time), and say why you skip the rest.
7. **Examiner (new chat).** **+** → pick `examiner` → "start". Give it: the roster and GitHub
   usernames, "the current HEAD" as the version, your commit links, the Streamlit link, and the
   `pytest` output. **Answer its questions yourselves, as a team, with no AI writing the answers**
   (it asks who is speaking). Then: "Save the results from our conversation to AI_LOG.md".
   Commit and push.
8. **Fill the placeholders** in the README: names, usernames, contributions, live link.
9. **Take two screenshots of the app** as a backup in case the Wi-Fi or Streamlit is down.

## Submit on Brightspace
- The Streamlit app link
- The GitHub repo link (private? `velthuis` must be a collaborator)

## Before class
- Open the app 10 minutes early (Streamlit Cloud apps go to sleep and take ~30 s to wake).
- Rehearse `docs/demo-script.md` once with a timer: 5–7 minutes, everyone speaks.
