import argparse
import json
import sys


def evaluate(release):
    if not isinstance(release, dict):
        return ["release metadata must be a JSON object"]
    errors = []
    environment = release.get("environment")
    if environment not in {"development", "staging", "production"}:
        errors.append("environment must be development, staging, or production")
        return errors
    if not isinstance(release.get("approvals", 0), int) or isinstance(release.get("approvals", 0), bool):
        errors.append("approvals must be an integer")
        return errors
    error_budget = release.get("error_budget_consumed", 0)
    if not isinstance(error_budget, (int, float)) or not 0 <= error_budget <= 1:
        errors.append("error budget consumption must be between 0 and 1")
        return errors
    required_approvals = 2 if environment == "production" else 1
    if release.get("approvals", 0) < required_approvals:
        errors.append(f"requires {required_approvals} approval(s) for {environment}")
    rollback_ref = release.get("rollback_ref")
    if environment == "production" and (not isinstance(rollback_ref, str) or not rollback_ref.strip()):
        errors.append("production releases require rollback_ref")
    if error_budget > 0.5:
        errors.append("error budget consumption exceeds 50%")
    if release.get("has_migration") and release.get("migration_strategy") not in {"expand-contract", "backward-compatible"}:
        errors.append("migration needs an approved compatibility strategy")
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    args = parser.parse_args()
    with open(args.input, encoding="utf-8") as source:
        errors = evaluate(json.load(source))
    if errors:
        print("REJECTED")
        print("\n".join(f"- {error}" for error in errors))
        sys.exit(1)
    print("APPROVED")
