"""Read-only by default. Activate only from protected main under delegated authority."""
import argparse
import os
import json
from pathlib import Path

from ci import cda_review_job_admission as base

REGISTRY = Path(__file__).resolve().parents[1] / "governance/CDA_REVIEW_ADMISSION_007.json"
JOB = dict(issue=79, pr=78, assignment_id="CDA-REV-ATLAS-007", chapter="C01-C23",
           head="330ff7dd8ef9d70cf8cc1fd27f9dde34e37b7761")


def load_jobs():
    data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    if (data.get("schema") != "GCL-CDA-REVIEW-ADMISSION/1"
            or data.get("campaign") != base.CAMPAIGN or data.get("jobs") != [JOB]):
        base.fail("unexpected frozen Atlas review registry")
    return data["jobs"]


def project(execute=False):
    job, = load_jobs()
    state = base.validate_job(job, *base.read_job(job))
    print(job["assignment_id"], state)
    if not execute:
        return
    if (os.environ.get("GITHUB_REPOSITORY") != base.REPO
            or os.environ.get("GITHUB_REF") != "refs/heads/main"):
        base.fail("protected main required")
    if state in {"admit", "finish_fields"}:
        base.set_fields(job)
        base.add_labels(job)
    elif state == "finish_labels":
        base.add_labels(job)
    elif state == "finish_body":
        issue, _, _, _ = base.read_job(job)
        base.update_body(job, issue)
    if base.validate_job(job, *base.read_job(job)) not in {"already_available", "already_returned"}:
        base.fail("incomplete admission readback")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--execute", action="store_true")
    project(parser.parse_args().execute)
