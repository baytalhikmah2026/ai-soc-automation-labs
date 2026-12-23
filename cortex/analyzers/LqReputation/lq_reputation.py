"""The outer part: takes the question from Cortex, asks lq_judge, and hands back the report."""
from cortexutils.analyzer import Analyzer

from lq_judge import judge
from lq_lookup import read_book


def colour(score):
    if score is None or score < 40:
        return "info"
    return "malicious" if score >= 80 else "suspicious"


class LqReputation(Analyzer):
    def run(self):
        try:
            answer = judge(self.get_data(), read_book())
        except ValueError as problem:
            self.error(f"No answer: {problem}")
        self.report(answer)

    def summary(self, raw):
        """Two short labels, because these are two questions: how bad, and how sure?"""
        score = "unknown" if raw["score"] is None else f"{raw['score']}/100"
        return {"taxonomies": [
            self.build_taxonomy(colour(raw["score"]), "Lindqvist", "Score", score),
            self.build_taxonomy("info", "Lindqvist", "Confidence", raw["confidence"]),
        ]}

    def artifacts(self, raw):
        """We don't want new observables made out of our report."""
        return []


if __name__ == "__main__":
    LqReputation().run()
