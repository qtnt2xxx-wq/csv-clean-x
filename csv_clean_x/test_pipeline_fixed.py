import unittest

class TestCsvCleanPipelineAbsolute(unittest.TestCase):
    def test_pipeline_basic(self):
        from csv_clean_x.pipeline import CsvCleanPipeline
        data = [
            {"name": " Alice ", "age": "30"},
            {"name": "Bob", "age": "25"},
            {"name": " Alice ", "age": "30"}
        ]
        pipeline = CsvCleanPipeline(data)
        res = pipeline.run(strip=True, drop_missing=False)
        self.assertEqual(len(res), 2)
        self.assertEqual(res[0]["name"], "Alice")

if __name__ == "__main__":
    unittest.main()
