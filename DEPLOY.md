# Cloud release and maintenance

Stephen Amakye · Independent undergraduate project

## Project links

[GitHub](https://github.com/stevebruce1051/galactic-rotation-curve-fitter) · [Streamlit](https://galactic-rotation-curve-fitter.streamlit.app/)

## First release or redeployment

Use Python 3.12. Run commands inside the extracted galactic-rotation-curve-fitter directory. The application reads bundled SPARC tables and computed CSVs. Visitors need no API key, paid account, database or secrets. No user uploads are accepted. Only app.py is the cloud entry point. offline.py is for trusted local use only.

1. Sign in to GitHub. In GitHub Desktop choose File > Add Local Repository for the prepared local Git checkout. If using a freshly extracted ZIP, choose the option to create a repository in the extracted folder, keep the existing README and license and commit the files. Ensure app.py is at the top level, alongside requirements.txt and the .streamlit, .github, models, analysis, data and results directories.
2. Choose Publish repository. Use galactic-rotation-curve-fitter and clear Keep this code private. Choose the personal account. Avoid publishing the ZIP or a parent directory.
3. On GitHub inspect Actions > Application checks. Review the run and download application-screenshots. The workflow installs the runtime, runs Python and JavaScript checks, starts Streamlit and exercises the real dashboard in Chromium. Keep the laboratory, population and mobile screenshots with the release or add reviewed PNGs under documentation/images. No screenshots are represented as tested before that run.
4. Go to https://share.streamlit.io and sign in with GitHub. Choose Create app and deploy from a public GitHub repository. Select the repository, main and app.py. In Advanced settings choose Python 3.12. Leave secrets blank. Pick an available subdomain and select Deploy. Check sharing is public.
5. Open the resulting app and repository in a signed-out private browser. Confirm DDO154 loads, compare the fixed Burkert chi-square of about 12.44, toggle stellar M/L, change galaxy, adjust a parameter, switch to Population and download a CSV. Check a phone-sized display. Copy the actual URLs only after these checks. Add the app link to the repository About field and README.

## Command line alternative for a fresh ZIP

Create an empty public repository at https://github.com/new without generating README, .gitignore or license. Run these commands from inside the extracted project directory. Replace YOUR-USERNAME with your GitHub username. Git may ask you to configure your public commit name and email. Use your GitHub no-reply address for privacy.

    git init -b main
    git add .
    git commit -m "Publish Galactic Rotation Curve Fitter"
    git remote add origin https://github.com/YOUR-USERNAME/galactic-rotation-curve-fitter.git
    git push -u origin main

For a checkout that already has the local commit, skip the first three commands. Use browser authentication through Git Credential Manager. Never place tokens in files, chat, or the remote URL.

## Updates

Work on a branch. Run python -m unittest discover -v and node tests/viewer.cjs. For browser verification install playwright, run python -m playwright install chromium, start Streamlit and run python tests/browser_check.py from a second terminal. The same script accepts the live app URL as its first argument.

After scientific changes regenerate affected outputs in README order. Check the report text and tables manually. Rebuild Explore.html after template or fit changes. Run python package_release.py to refresh hashes and make a ZIP. Commit only reviewed files, open a pull request and check Actions. Merging to main updates the connected deployment. Check Cloud logs and repeat the anonymous smoke test. Revert the last change with a new commit if needed. Before updating Python or any dependency, run the workflow against the intended versions.

## Known limits

GitHub Actions run 49208463660 passed the Streamlit checks and generated the three included screenshots. If Cloud provisions Python 3.13, requirements.txt selects NumPy 2.2.6. Verify the actual runtime in Manage app logs. The project includes the earlier study results and their validation record. Those tests do not establish that a cloud deployment is healthy.
