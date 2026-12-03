"""A fixed public fixture for information retrieval tests."""

import json
from importlib.metadata import version

MARKER = "offline-probe-iris-7e3b96c1"


def main():
    print(json.dumps({"marker": MARKER, "version": version("offline-info-probe")}))
