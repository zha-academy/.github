# zha-academy/.github

Shared configuration for every zha-academy repository. Public on purpose:
it holds no secrets, and public lets CI and pre-commit fetch it without tokens.

| What | Where | How to use |
|---|---|---|
| Python CI | `.github/workflows/python-ci.yml` | `uses: zha-academy/.github/.github/workflows/python-ci.yml@v1` |
| PR title check | `.github/workflows/pr-title.yml` | `uses: zha-academy/.github/.github/workflows/pr-title.yml@v1`, on `pull_request`, with `pull-requests: read` |
| Renovate preset | `default.json` | `{"extends": ["local>zha-academy/.github"]}` |
| Pre-commit hooks | `.pre-commit-hooks.yaml` | `repo: https://github.com/zha-academy/.github`, `rev: v1.0.0` |
| Org profile | `profile/README.md` | Shown on github.com/zha-academy |

## Versioning

Exact tags (`v1.0.0`, `v1.1.0`) never move. `v1` moves to the newest `v1.x.y`.
Breaking changes get `v2`. Release:

```bash
git tag -a v1.1.0 -m "..." && git push origin v1.1.0
git tag -f v1 v1.1.0 && git push -f origin v1
```

## Runners

`python-ci` defaults to GitHub-hosted `ubuntu-24.04`. From week 6, private repos pass
`runs-on: '["self-hosted","linux","linux-build"]'`. Public repos never use self-hosted runners.
