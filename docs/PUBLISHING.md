# Publishing this project on GitHub

You can do all of this in the browser.

## 1. Create the public repository

1. Sign in at github.com and choose **New repository**.
2. Name it `marketing-department` (or anything you like). Set it to **Public**. Don't add a README, because this project has one.
3. Upload every file and folder from this project (drag them onto the page, or use **Add file > Upload files**). Make sure `.github`, `docs`, `dist`, `skills-src`, `templates`, `automation` and `scripts` are all there, along with `README.md`, `LICENSE` and `NOTICE.md`.
4. Commit to the `main` branch.

Using the command line instead:

```bash
git init -b main
git add .
git commit -m "Initial release"
git remote add origin https://github.com/shubham-chinchalkar/marketing-department.git
git push -u origin main
```

## 2. Turn on the website

1. Go to **Settings > Pages**.
2. Under **Build and deployment**, choose **Deploy from a branch**, branch **main**, folder **/docs**, then **Save**.
3. After a minute the site is live at `https://shubham-chinchalkar.github.io/marketing-department/`.
4. Put that address in the repository's **About** box and in the README.

## 3. Make it a template (so people can make private copies)

**Settings > General > Template repository**, tick it. People can then press **Use this template** and choose **Private** for their automation.

## 4. Before every release

- Run `python3 scripts/build_skills.py` and commit the rebuilt zips.
- Run `python3 -m unittest discover -s automation/tests`.
- Search the repository for anything personal: names of real clients, real numbers, keys.
- Add a tag or release (for example `v1.0.0`) and paste the matching `CHANGELOG.md` entry.

## 5. The licence

The project is under the MIT Licence in `LICENSE`, copyright shubhamchinchalkar. People may use, copy, change and sell it, provided they keep your copyright notice. If you later add other people's material, record it in `NOTICE.md`.
