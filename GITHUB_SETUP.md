# GitHub setup

This is a fresh sanitized repository tree with no old `.git` history and no remote.

```bash
cd <this folder>
git init -b main
git add .
git commit -m "Initial sanitized research release"
# create an empty repository on GitHub, then:
# git remote add origin https://github.com/<your-account>/<repo>.git
# git push -u origin main
```

Before pushing: confirm author/contact preferences, add repository description/topics, and check that the GitHub account uses the intended name. Never copy the old FinAgent `.git` directory.
