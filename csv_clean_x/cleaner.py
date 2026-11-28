class CsvCleaner:
    @staticmethod
    def strip_strings(row):
        return {k: v.strip() if isinstance(v, str) else v for k, v in row.items()}
