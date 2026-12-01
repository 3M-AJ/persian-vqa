import json
import unittest

from app import format_message_pair
from gateway import normalize_model_boxes


class GroundingTests(unittest.TestCase):
    def test_normalizes_valid_boxes_and_rejects_invalid_ones(self):
        boxes = [
            {"image": "A", "bbox": [100, 200, 600, 900]},
            {"image": "B", "bbox": [0, 0, 1000, 1000]},
            {"image": "A", "bbox": [600, 200, 100, 900]},
            {"image": "A", "bbox": [0, 0, 1001, 100]},
            {"image": "A", "bbox": [0, 0, float("nan"), 100]},
        ]
        self.assertEqual(normalize_model_boxes(boxes, {"A"}), [
            {"image": "A", "box": {"x1": 0.1, "y1": 0.2, "x2": 0.6, "y2": 0.9}}
        ])
        self.assertEqual(normalize_model_boxes(None, {"A"}), [])

    def test_message_restores_saved_boxes(self):
        boxes = [{"image": "A", "box": {"x1": 0.1, "y1": 0.2, "x2": 0.6, "y2": 0.9}}]
        rows = [
            {"sender": "user", "content": "گل چیست؟"},
            {"sender": "assistant", "id": "1", "content": "گل", "metadata_json": json.dumps({"boxes": boxes})},
        ]
        self.assertEqual(format_message_pair(rows)[0]["boxes"], boxes)


if __name__ == "__main__":
    unittest.main()
