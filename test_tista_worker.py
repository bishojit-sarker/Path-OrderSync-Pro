import tempfile
import unittest
from pathlib import Path

import tista_worker as tw


class TestTistaWorker(unittest.TestCase):
    def test_sanitize_path_segment(self):
        self.assertEqual(tw.sanitize_path_segment('Pixel Path (P2) / Test:*?'), "Pixel Path (P2) _ Test_")
        self.assertEqual(tw.sanitize_path_segment("   "), "Unknown")

    def test_parse_tista_orders_json_nested(self):
        payload = {
            "orders": [
                {
                    "order_number": "#460382",
                    "order_assignments": [
                        {"id": 101, "status": "scheduled_fulfillment", "location_name": "Pixel Path (P2)"},
                        {"id": 102, "status": "fulfilled", "location_name": "Cutout Edge"},
                    ],
                }
            ]
        }
        rows = tw.parse_tista_orders_json(payload)
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0]["order_id"], "460382")
        self.assertEqual(rows[0]["assignment_id"], "101")
        self.assertEqual(rows[0]["status"], "scheduled_fulfillment")
        self.assertEqual(rows[1]["vendor"], "Cutout Edge")

    def test_parse_completed_links_html_multi_vendor_multi_link(self):
        sample_html = """
        <html><body>
          <h3>Images</h3>
          <a href="https://www.dropbox.com/search/work?path=%2F&query=460382">Open files in Dropbox</a>
          <p><strong>Completed links - </strong></p>
          <div class="border border-1 rounded p-2 mb-2 bg-white">
            <h4>Added by <span class="badge rounded"><i class="bi bi-geo-alt"></i>Pixel Path (P2)</span></h4>
            <div class="mt-2"><strong>Completed</strong></div>
            <div><a target="_blank" href="https://www.dropbox.com/t/abc123">link1</a></div>
            <div><a target="_blank" href="https://www.dropbox.com/scl/fo/xyz/folder?rlkey=1&dl=0">link2</a></div>
          </div>
          <div class="border border-1 rounded p-2 mb-2 bg-white">
            <h4>Added by <span class="badge rounded">Cutout Edge</span></h4>
            <div><a href="https://www.dropbox.com/t/def456">link3</a></div>
          </div>
        </body></html>
        """
        res = tw.parse_completed_links_html(sample_html)
        self.assertEqual(set(res.keys()), {"Pixel Path (P2)", "Cutout Edge"})
        self.assertEqual(len(res["Pixel Path (P2)"]), 2)
        self.assertEqual(res["Cutout Edge"], ["https://www.dropbox.com/t/def456"])

    def test_to_dropbox_download_url(self):
        share = "https://www.dropbox.com/scl/fo/xyz/folder?rlkey=1&dl=0"
        self.assertIn("dl=1", tw.to_dropbox_download_url(share))
        transfer = "https://www.dropbox.com/t/abc123"
        self.assertEqual(tw.to_dropbox_download_url(transfer), transfer)

    def test_extract_assignment_header_url(self):
        html = '<turbo-frame id="order_assignment_752725_header" src="/team_coordinator/789/assignment_header/752725"></turbo-frame>'
        self.assertEqual(
            tw.extract_assignment_header_url(html, "https://tista.app", "752725"),
            "https://tista.app/team_coordinator/789/assignment_header/752725",
        )

    def test_atomic_json_roundtrip(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "_ordersync_tista_state.json"
            data = {"worker_status": "idle", "orders": {"460382": {"status": "completed"}}}
            tw.atomic_write_json(p, data)
            loaded = tw.load_json_safe(p, {})
            self.assertEqual(loaded, data)


if __name__ == "__main__":
    unittest.main()
