import os

line = "Tip: Pressing snooze does not skip the level; it only respawns you at 7:04 with less health and the same rent boss."

# Gate self-check: 1-160 chars, at most 25 words, single sentence.
assert 1 <= len(line) <= 160, len(line)
assert len(line.split()) <= 25, len(line.split())
assert "\n" not in line and line.endswith(".")
assert line.count(".") == 1 and "!" not in line and "?" not in line

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(line)
