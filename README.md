# Release Readiness Gate

A lightweight DevOps policy gate that evaluates deployment metadata before a release proceeds. It is intended for a CI job, release bot, or pre-deploy command.

## Checks

- Change approvals meet the selected environment threshold.
- Production deployments include a rollback reference.
- Error budget consumption remains below the policy limit.
- Database migrations have an explicit compatibility strategy.

## Run

```powershell
python gate.py --input examples/production-release.json
python -m unittest discover -s tests
```

The command exits `0` when the release is approved and `1` when policy violations exist.
