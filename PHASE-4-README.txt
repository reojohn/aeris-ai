AERIS AI — Phase 4: branding-only patch

Baseline: aerial-threat-browser-react-tailwind-identical-4class (2).zip
Keep a backup before applying. Extract this ZIP into the project root (the folder containing package.json and src).
Open Git Bash in that folder. Run:
  git apply --check phase-4-branding.patch
  git apply phase-4-branding.patch
If the check fails, stop; your files may differ from the baseline. Do not force the patch.
To undo only these changes:
  git apply --reverse phase-4-branding.patch

Only public-facing text in index.html and src/App.jsx is changed. Original logo artwork, backend, model, API, detection logic, styling and dependencies are not modified. Phase 5 will address logo artwork separately.
Validation: patch check, application, exact text comparison and reverse check passed on an isolated copy of the two original files. No live inference or browser test performed.
