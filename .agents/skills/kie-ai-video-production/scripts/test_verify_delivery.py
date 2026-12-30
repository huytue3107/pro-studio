import copy
import unittest

from verify_delivery import verify


class DeliveryChecks(unittest.TestCase):
    def setUp(self):
        self.brief = {
            "model": "bytedance/seedance-2-fast",
            "task_id": "task_fixture",
            "duration_seconds": 12.0,
            "width": 720,
            "height": 1280,
        }
        self.task = {"code": 200, "data": {
            "taskId": "task_fixture", "model": self.brief["model"],
            "state": "success", "creditsConsumed": 0,
            "response": {"resultUrls": ["https://example.test/clip.mp4"]},
        }}
        self.probe = {"format": {"format_name": "mov,mp4,m4a,3gp,3g2,mj2", "duration": "12.0"},
                      "streams": [{"codec_type": "video", "width": 720, "height": 1280,
                                   "avg_frame_rate": "30/1", "duration": "12.0"}]}

    def test_valid_video_and_zero_credits(self):
        report = verify(self.brief, self.task, self.probe)
        self.assertTrue(report["passed"])
        self.assertEqual(report["credits_consumed"], 0)

    def test_body_error_is_not_success(self):
        self.task["code"] = 402
        self.assertFalse(verify(self.brief, self.task, self.probe)["passed"])

    def test_model_mismatch(self):
        self.task["data"]["model"] = "image-only-model"
        self.assertFalse(verify(self.brief, self.task, self.probe)["passed"])

    def test_task_mismatch(self):
        self.task["data"]["taskId"] = "unrelated-task"
        self.assertFalse(verify(self.brief, self.task, self.probe)["passed"])

    def test_not_terminal_success(self):
        for state in ["generating", "fail", None]:
            self.task["data"]["state"] = state
            self.assertFalse(verify(self.brief, self.task, self.probe)["passed"])

    def test_missing_cost_is_unknown(self):
        del self.task["data"]["creditsConsumed"]
        self.assertIsNone(verify(self.brief, self.task, self.probe)["credits_consumed"])

    def test_still_image_cannot_be_video_delivery(self):
        self.probe["format"]["format_name"] = "png_pipe"
        self.assertFalse(verify(self.brief, self.task, self.probe)["passed"])

    def test_wrong_dimensions(self):
        self.probe["streams"][0]["width"] = 1280
        self.assertFalse(verify(self.brief, self.task, self.probe)["passed"])

    def test_wrong_duration(self):
        self.probe["streams"][0]["duration"] = "10"
        self.assertFalse(verify(self.brief, self.task, self.probe)["passed"])

    def test_fractional_duration_one_frame_tolerance(self):
        self.brief["duration_seconds"] = 23.47
        self.probe["streams"][0]["duration"] = "23.466667"
        self.assertTrue(verify(self.brief, self.task, self.probe)["passed"])

    def test_unknown_duration_does_not_pass(self):
        del self.probe["streams"][0]["duration"]
        self.probe["format"]["duration"] = "N/A"
        self.assertFalse(verify(self.brief, self.task, self.probe)["passed"])

    def test_result_json_fallback(self):
        del self.task["data"]["response"]
        self.task["data"]["resultJson"] = '{"resultUrls":["https://example.test/out.mp4"]}'
        self.assertTrue(verify(self.brief, self.task, self.probe)["passed"])

    def test_last_frame_is_not_result_video(self):
        self.task["data"]["response"] = {"lastFrameUrl": ["https://example.test/out.png"]}
        self.assertFalse(verify(self.brief, self.task, self.probe)["passed"])

    def test_missing_contract_is_rejected(self):
        brief = copy.deepcopy(self.brief)
        del brief["duration_seconds"]
        with self.assertRaises(ValueError):
            verify(brief, self.task, self.probe)

    def test_missing_model_not_assumed(self):
        del self.task["data"]["model"]
        self.assertFalse(verify(self.brief, self.task, self.probe)["passed"])


if __name__ == "__main__":
    unittest.main()
