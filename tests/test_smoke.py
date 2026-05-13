import unittest


class PackageSmokeTests(unittest.TestCase):
    def test_package_imports_with_version(self):
        import astrobio_targets

        self.assertRegex(astrobio_targets.__version__, r"^\d+\.\d+\.\d+")

    def test_cli_help_exits_successfully(self):
        from astrobio_targets.cli import main

        with self.assertRaises(SystemExit) as exc:
            main(["--help"])

        self.assertEqual(0, exc.exception.code)


if __name__ == "__main__":
    unittest.main()
