"""The outer part: takes the question from Cortex, asks lq_lookup, and hands back the report."""
from cortexutils.analyzer import Analyzer

from lq_lookup import find, read_book

# What colour does the label get? Cortex knows info, safe, suspicious and malicious
COLOURS = {"attacker": "malicious", "own": "info", "members": "info", "unknown": "info"}


class LqReputation(Analyzer):
    def run(self):
        try:
            book = read_book()
            hits = find(self.get_data(), book)
        except ValueError as problem:
            self.error(f"No answer: {problem}")
        self.report({
            "known": bool(hits),
            "hits": hits,
            "book": {"as_of": book["as_of"], "entries": len(book["entries"])},
        })

    def summary(self, raw):
        """The short label for the list of observables."""
        kinds = [hit["kind"] for hit in raw["hits"]] or ["unknown"]
        return {"taxonomies": [self.build_taxonomy(COLOURS[kind], "Lindqvist", "Known", kind) for kind in kinds]}

    def artifacts(self, raw):
        """We don't want new observables made out of our report."""
        return []


if __name__ == "__main__":
    LqReputation().run()
