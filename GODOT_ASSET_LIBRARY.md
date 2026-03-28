# Submitting to the Godot Asset Library

This project follows the [official submission guidelines](https://docs.godotengine.org/en/latest/community/asset_library/submitting_to_assetlib.html): root `LICENSE`, `.gitignore`, English description, and assets under `addons/<name>/`.

## What you need from this repo (after pushing to GitHub/GitLab)

| Field (Asset Library form) | What to use |
| --- | --- |
| **Repository URL** | The **browse** URL of your repo, e.g. `https://github.com/YOUR_USER/bundles-intelliverse-x` (not the `.git` clone URL). |
| **Download commit** | The **40-character Git commit SHA** of the revision you want users to download. After pushing: `git rev-parse HEAD` (or copy from GitHub commit page). |
| **Download URL** | The Asset Library **computes** the archive URL from host + repo + commit. For GitHub it is effectively: `https://github.com/YOUR_USER/bundles-intelliverse-x/archive/COMMIT_SHA.zip` — you do not paste this manually if the form asks only for the commit hash. |
| **Hash** | The site does not always show a separate “file hash” field; reviewers/users may SHA256 the downloaded ZIP locally. Use `tools/print_assetlib_submission.py` after `git init` and commit to print the commit SHA and (optionally) `git archive` SHA256. |

## One repo vs two listings

This repository contains **both** sprite and audio addons. The Asset Library download is typically the **full repository ZIP** for that commit. That means:

- **Option A — One Asset Library entry:** Describe both addons; users get one ZIP with everything.
- **Option B — Two entries (sprites only vs audio only):** Either accept that both downloads include the full repo, or maintain **two separate repositories** (or branches with different histories) so each listing’s archive matches the product description.

## Icon URL

The form requires a **square** icon (PNG/JPG, at least 128×128). Host the file so the URL is a **direct** raw file link. For GitHub, use `https://raw.githubusercontent.com/YOUR_USER/bundles-intelliverse-x/COMMIT_OR_BRANCH/path/to/icon.png`.

## License on the form

Select **CC BY** (or the closest match offered) so it matches the root `LICENSE` file.
