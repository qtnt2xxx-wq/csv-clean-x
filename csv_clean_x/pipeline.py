from .cleaner import CsvCleaner

class CsvCleanPipeline:
    def __init__(self, data):
        self.data = data

    def run(self, strip=True, drop_missing=False):
        res = self.data
        if strip:
            res = [CsvCleaner.strip_strings(r) for r in res]
        if drop_missing:
            res = [r for r in res if all(r.values())]
        # remove duplicates
        seen = []
        unique_res = []
        for r in res:
            if r not in seen:
                seen.append(r)
                unique_res.append(r)
        return unique_res
