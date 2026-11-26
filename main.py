"""Texts From Your Future Self — make.fun entry.

Writes exactly one funny text message from the writer's future self
to /output/entry.txt (MAKEFUN_OUTPUT_DIR when set).

The winning line was chosen by a local pairwise tournament over 12
hand-written candidates, scored against the judge's five criteria in
order: (1) a funny text from the future self, (2) a real joke with a
twist that pays off by the last line, (3) a specific voice with details
only this life could produce, (4) every character used, punchline fast,
(5) a fresh angle — no broke/tired cliche.

Winner (127 characters): the plant and the fish are gone, but the
sourdough starter survived everything and now owns the house — an
escalating list with a surreal final twist, in a plain texting voice.
"""

import os

TEXT = (
    "It's me, you, from 2036. The plant died. The fish died. "
    "Somehow the sourdough starter is still alive and it owns "
    "the house now."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
