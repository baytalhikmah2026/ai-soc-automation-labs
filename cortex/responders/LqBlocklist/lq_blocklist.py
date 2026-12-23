"""Asks the blocklist service to put an address on the lab blocklist, or to take it off again."""
import json
import urllib.error
import urllib.request

from cortexutils.responder import Responder

TAGS = {"block": "lab-blocked", "unblock": "lab-unblocked"}


class LqBlocklist(Responder):
    def __init__(self):
        super().__init__()
        self.action = self.get_param("config.service")    # block or unblock, from the label
        self.token = self.get_param("config.token", None, "The token for the blocklist is missing")

    def run(self):
        approvals = [tag for tag in self.get_param("data.tags", []) if tag.startswith("approved-by:")]
        request = {
            "address": self.get_param("data.data"),
            "case": self.get_param("data.case.caseId"),
            "approved_by": approvals[0].removeprefix("approved-by:") if approvals else "",
            "requested_by": self.get_param("parameters.user", "").split("@")[0],
        }
        self.report(self.ask(request))

    def ask(self, request):
        """Knock at the service. Every answer that isn't a clear yes ends as an error in the case."""
        letter = urllib.request.Request(
            f"http://blocklist:8000/{self.action}", data=json.dumps(request).encode(),
            headers={"Content-Type": "application/json", "Authorization": f"Bearer {self.token}"},
        )
        try:
            with urllib.request.urlopen(letter, timeout=20) as answer:
                return json.load(answer)
        except urllib.error.HTTPError as no:
            self.error(f"Refused: {json.load(no).get('reason')}. Nothing has been changed.")
        except OSError:
            self.error("The blocklist service doesn't answer. Don't assume that anything has been changed.")

    def operations(self, raw):
        """A tag at the address, so that everybody sees it in the case."""
        return [self.build_operation("AddTagToArtifact", tag=TAGS[self.action])]


if __name__ == "__main__":
    LqBlocklist().run()
