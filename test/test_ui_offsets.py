"""The menus' shared data is read by field, not by the x86 byte offset."""
import os, re, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class UiOffsets(unittest.TestCase):
    def test_shared_ui_info_by_field(self):
        # a stride of 42 ints (mapInfo is 41) made StartServer read typeBits as a name;
        # on x64 every one of these offsets is another field
        with open(os.path.join(ROOT, 'src/PC/ui_mp/ui_main_mp.c'), encoding='latin-1') as f:
            text = f.read()
        self.assertEqual(re.findall(r'\(byte \*\)&sharedUiInfo\b.*', text), [])


if __name__ == '__main__':
    unittest.main()
