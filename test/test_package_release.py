import os, sys, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))

import package_release


class PackageRelease(unittest.TestCase):
    def test_notices_carry_every_license_the_binaries_need(self):
        text = package_release.third_party(ROOT)
        for needed in ('Copyright (c) 2020 YaoYuan', 'Copyright (c) 2022 iBuddie', 'Apache License',
                       'Independent JPEG Group', 'Xiph.org', 'Sam Lantinga'):
            self.assertIn(needed, text)

    def test_mit_notices_are_whole_and_once(self):
        notices = package_release.mit_notices(ROOT)
        self.assertEqual(len(notices), len(set(notices)))
        for n in notices:
            self.assertIn('Permission is hereby granted', n)
            self.assertTrue(n.endswith('SOFTWARE.'), n[-80:])

    def test_readme_names_the_version_and_the_exact_source(self):
        for package in package_release.PACKAGES:
            text = package_release.readme(package, 'v9.9.9', 'abc123')
            self.assertIn('v9.9.9', text)
            self.assertIn('/tree/abc123', text)

    def test_servers_are_stock_13(self):
        for package in ('windows-server', 'linux-server'):
            self.assertIn('-DCOD2_PLUS_PROTOCOL=OFF', package_release.PACKAGES[package][0])


if __name__ == '__main__':
    unittest.main()
