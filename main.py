"""An excuse for a forgotten birthday, panic included."""
import os

OPENING = "I didn't forget your birthday"
RITUAL = "I was honoring it the ancient way"
PANIC = "panicking at 11:58 p.m."
CARD = "mailing a gas-station card that just says 'Congrats on the baby.'"
assert len(OPENING + RITUAL + PANIC + CARD) < 200

line = f"{OPENING} — {RITUAL}, by {PANIC} and {CARD}"
if len(line) > 200 or "\n" in line:
    raise SystemExit("excuse rejected: keep the panic to one line")

places = ["/output", os.environ.get("MAKEFUN_OUTPUT_DIR"), os.getcwd()]
chosen = next((p for p in places if p and os.path.isdir(p)), os.getcwd())

os.makedirs(chosen, exist_ok=True)
with open(os.path.join(chosen, "entry.txt"), "w", encoding="utf-8") as out:
    out.write(line + "\n")

print(line)
