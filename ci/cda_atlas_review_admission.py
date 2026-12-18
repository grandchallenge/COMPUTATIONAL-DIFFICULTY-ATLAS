"""Read-only by default. Activate only after a non-author-approved protected merge."""
import argparse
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


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--execute", action="store_true")
    base.project(load_jobs(), parser.parse_args().execute)
