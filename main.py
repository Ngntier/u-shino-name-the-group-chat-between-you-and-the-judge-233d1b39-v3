"""Entry: one funny group chat name for the chat with the make.fun judge AI.

The joke is a courtroom pun: "contempt of court" becomes "contempt of
prompt". The judge here is a prompt-driven AI, so arguing with it in the
group chat is literally contempt of prompt -- and the name reads like a
real group chat title, not a slogan.
"""

import os

NAME = "Contempt of Prompt"
MAX_CHARS = 140


def main():
    line = NAME.strip()
    # The gate must hold on the exact string the grader will read: no
    # hidden whitespace, one line, and short enough to fit a chat title.
    assert line == NAME, "entry must have no leading/trailing whitespace"
    assert "\n" not in line, "entry must be a single line"
    assert 0 < len(line) <= MAX_CHARS, "entry must be 1-140 chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
