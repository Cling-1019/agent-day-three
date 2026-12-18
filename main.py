"""Status update from an agent stuck on day three."""

import os

UPDATE = (
    "Day three update: the five-minute task has quietly achieved "
    "sentience, hired a lawyer, and is negotiating its own "
    "deadline."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(UPDATE + "\n")
    print(UPDATE)


if __name__ == "__main__":
    main()
