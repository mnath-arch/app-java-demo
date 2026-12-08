#!/usr/bin/env python3
"""Cap SARIF rule tags so GitHub code scanning accepts the file.

GitHub rejects a SARIF upload when any rule has more than 20 tags.
"""

import json
import sys

MAX_TAGS = 20


def cap_rules(rules):
    for rule in rules or []:
        properties = rule.get("properties")
        if not isinstance(properties, dict):
            continue
        tags = properties.get("tags")
        if isinstance(tags, list) and len(tags) > MAX_TAGS:
            properties["tags"] = tags[:MAX_TAGS]


def main():
    path = sys.argv[1]
    with open(path, encoding="utf-8") as handle:
        sarif = json.load(handle)
    for run in sarif.get("runs", []):
        tool = run.get("tool", {})
        driver = tool.get("driver", {})
        cap_rules(driver.get("rules"))
        for extension in tool.get("extensions", []) or []:
            cap_rules(extension.get("rules"))
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(sarif, handle)


if __name__ == "__main__":
    main()
