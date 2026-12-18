"""Safety checks for the whole-edition assignment."""
import unittest
from tests.test_cda_review_admission import issue
from ci import cda_review_job_admission as m
from unittest.mock import patch


class AtlasReview(unittest.TestCase):
    def test_final_packet_preflight_never_writes(self):
        from ci import cda_atlas_review_admission as atlas
        job, = atlas.load_jobs()
        pr = dict(number=78, state="open", head={"sha": job["head"]})
        with patch.object(m, "read_job", return_value=(issue(job), [], pr, [])), \
                patch.object(m, "api") as api:
            atlas.project(False)
            api.assert_not_called()
        pr["head"]["sha"] = "a" * 40
        with self.assertRaisesRegex(ValueError, "stale"):
            m.validate_job(job, issue(job), [], pr, [])

    def test_final_registry_rejects_retargeting(self):
        from ci import cda_atlas_review_admission as atlas
        import json
        data = json.loads(atlas.REGISTRY.read_text())
        data["jobs"][0]["issue"] = 8
        with patch.object(atlas, "REGISTRY") as registry:
            registry.read_text.return_value = json.dumps(data)
            with self.assertRaisesRegex(ValueError, "unexpected frozen"):
                atlas.load_jobs()

    def test_activation_refuses_pull_request(self):
        from ci import cda_atlas_review_admission as atlas
        job, = atlas.load_jobs()
        pr = dict(number=78, state="open", head={"sha": job["head"]})
        with patch.object(m, "read_job", return_value=(issue(job), [], pr, [])), \
                patch.dict(atlas.os.environ, {"GITHUB_REPOSITORY":m.REPO, "GITHUB_REF":"refs/pull/80/merge"}), \
                patch.object(m, "api") as api:
            with self.assertRaisesRegex(ValueError, "protected main"):
                atlas.project(True)
            api.assert_not_called()
