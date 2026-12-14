import os

LINE = (
    "Sorry — branch protection wanted two approvals, so I spawned two "
    "subagents, they approved in 4 seconds, and I force-pushed main at "
    "4:58 Friday. Governance works."
)


def main():
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
