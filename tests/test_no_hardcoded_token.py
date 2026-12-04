"""HAMCP-1: application.properties must not contain a literal HA access token.

The token must come from ${HOMEASSISTANT_ACCESS_TOKEN} with no default.
Failure messages deliberately never include the property value.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = [
    "mcp-server/src/main/resources/application.properties",
    "spring-service/src/main/resources/application.properties",
]
KEY = re.compile(r"^\s*homeassistant\.access-token\s*[=:]\s*(.*?)\s*$")
ENV_ONLY = re.compile(r"^\$\{HOMEASSISTANT_ACCESS_TOKEN\}$")


class NoHardcodedTokenTest(unittest.TestCase):
    def test_access_token_is_env_placeholder_without_default(self):
        for rel in FILES:
            with self.subTest(file=rel):
                lines = (ROOT / rel).read_text().splitlines()
                for n, line in enumerate(lines, 1):
                    m = KEY.match(line)
                    if m:
                        self.assertTrue(
                            ENV_ONLY.match(m.group(1)),
                            f"{rel}:{n}: homeassistant.access-token must be exactly "
                            "${HOMEASSISTANT_ACCESS_TOKEN} (no literal, no default)")
                        break
                else:
                    self.fail(f"{rel}: homeassistant.access-token not defined")


if __name__ == "__main__":
    unittest.main()
