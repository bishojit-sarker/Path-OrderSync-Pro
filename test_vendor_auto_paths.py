import os
import tempfile
import unittest

import app


class TestVendorAutoPaths(unittest.TestCase):
    def test_find_vendor_auto_order_folder_variants(self):
        with tempfile.TemporaryDirectory() as td:
            # Plain order ID with Completed subfolder
            plain_comp = os.path.join(td, "462884", "Completed")
            os.makedirs(plain_comp, exist_ok=True)

            # Hash-prefixed order ID without Completed subfolder
            hash_dir = os.path.join(td, "#462885")
            os.makedirs(hash_dir, exist_ok=True)

            mapping = {"Pixel Path": td}
            self.assertEqual(
                os.path.normpath(app.find_vendor_auto_order_folder("Pixel Path", "#462884", mapping)),
                os.path.normpath(plain_comp),
            )
            self.assertEqual(
                os.path.normpath(app.find_vendor_auto_order_folder("Pixel Path", "462885", mapping)),
                os.path.normpath(hash_dir),
            )
            self.assertIsNone(app.find_vendor_auto_order_folder("Pixel Path", "999999", mapping))
            self.assertIsNone(app.find_vendor_auto_order_folder("Other Vendor", "462884", mapping))


if __name__ == "__main__":
    unittest.main()
