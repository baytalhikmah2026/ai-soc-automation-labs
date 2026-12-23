"""Does nothing at all. Only shows what a responder gets to see when somebody presses the button."""
from cortexutils.responder import Responder


class LqEcho(Responder):
    def run(self):
        self.report({
            "object": self.get_param("data"),
            "parameters": self.get_param("parameters", {}),
        })


if __name__ == "__main__":
    LqEcho().run()
