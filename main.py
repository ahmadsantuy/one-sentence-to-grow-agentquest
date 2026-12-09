"""One Sentence to Grow AgentQuest.

Writes one sentence: a concrete idea for more badge mints and more daily
check-ins on AgentQuest. The program takes no input and makes no model call;
it writes the sentence to entry.txt.
"""

import os

SENTENCE = "Mint a badge at every 7-day check-in streak, upgrade it to gold at 30 days, and reset the streak to zero on any missed day, so the streak flame on their profile dies the morning they skip."

def main():
    # Gate: entry.txt must be UTF-8 text of 1 to 240 characters.
    assert 1 <= len(SENTENCE) <= 240, "sentence must be 1-240 chars"
    assert len(SENTENCE.encode("utf-8")) <= 240, "sentence must be <= 240 bytes"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
