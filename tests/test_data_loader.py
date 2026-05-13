import os
import tempfile
import unittest
from pathlib import Path

from src.data_loader import balance_dataset, load_catalog_data, load_confirmed_data


class DataLoaderTests(unittest.TestCase):
    def test_load_confirmed_data_reads_nasa_csv_and_keeps_default_parameter_sets(self):
        df = load_confirmed_data()

        self.assertIn("default_flag", df.columns)
        self.assertEqual({1}, set(df["default_flag"].unique()))
        self.assertGreater(len(df), 0)

    def test_default_catalog_path_is_independent_of_current_working_directory(self):
        original_cwd = Path.cwd()
        with tempfile.TemporaryDirectory() as temp_dir:
            try:
                os.chdir(temp_dir)
                df = load_catalog_data()
            finally:
                os.chdir(original_cwd)

        self.assertEqual((4048, 112), df.shape)

    def test_balance_dataset_oversamples_each_habitability_class_to_majority_count(self):
        df = load_catalog_data()

        balanced = balance_dataset(df)

        self.assertEqual(
            {0: 3993, 1: 3993, 2: 3993},
            balanced["P_HABITABLE"].value_counts().sort_index().to_dict(),
        )


if __name__ == "__main__":
    unittest.main()
