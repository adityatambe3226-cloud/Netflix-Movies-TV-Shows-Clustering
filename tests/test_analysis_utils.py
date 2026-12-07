
import os
import sys
import unittest
import pandas as pd

# Add project root to Python path
PROJECT_ROOT = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)
sys.path.insert(0, PROJECT_ROOT)

from src.analysis_utils import (
    load_csv,
    validate_cluster_results,
    summarize_clusters
)


class TestAnalysisUtils(unittest.TestCase):

    def setUp(self):
        self.sample_data = pd.DataFrame({
            "show_id": ["s1", "s2", "s3", "s4"],
            "title": ["Movie A", "Show B", "Movie C", "Show D"],
            "type": ["Movie", "TV Show", "Movie", "TV Show"],
            "Cluster": [0, 1, 0, 1]
        })

    def test_validate_cluster_results(self):
        self.assertTrue(
            validate_cluster_results(self.sample_data)
        )

    def test_missing_required_column(self):
        invalid_data = self.sample_data.drop(columns=["title"])

        with self.assertRaises(ValueError):
            validate_cluster_results(invalid_data)

    def test_missing_cluster_values(self):
        invalid_data = self.sample_data.copy()
        invalid_data.loc[0, "Cluster"] = None

        with self.assertRaises(ValueError):
            validate_cluster_results(invalid_data)

    def test_summarize_clusters(self):
        summary = summarize_clusters(self.sample_data)

        self.assertEqual(len(summary), 2)
        self.assertEqual(
            summary["Total_Titles"].tolist(), [2, 2]
        )
        self.assertEqual(
            summary["Movies"].tolist(), [2, 0]
        )
        self.assertEqual(
            summary["TV_Shows"].tolist(), [0, 2]
        )

    def test_load_csv_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            load_csv("file_that_does_not_exist.csv")


if __name__ == "__main__":
    unittest.main()
