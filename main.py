"""Pitch the 1 kg high-protein pizza: every gram accounted for."""
import os, sys
ENTRY = ("One kilo, about 135 g protein. Dough (350 g): 200 g flour, 150 g 0% Greek yogurt, 1 tsp baking powder, salt; knead 3 min, rest 10 min, stretch on a tray. Sauce (120 g): passata, garlic, oregano, chilli. Cheese (150 g): mozzarella. Toppings: 200 g cooked chicken, 60 g turkey pepperoni, 120 g peppers, onion, sweetcorn. "
    "Bake at 250 C, 10-12 min, on a hot tray until crust blisters and pepperoni crisps. Chewy inside, crisp underneath; chilli and sweetcorn stop it tasting like a gym compromise. Cut in four: each quarter has about 34 g protein and eats like a Friday pizza, because it is one.")
MAX_LEN = 600
REQUIRED_PARTS = ("135 g protein", "350 g", "150 g", "200 g cooked chicken")
BAKE_MARKS = ("250 C", "34 g protein")
EXPECTED = (ENTRY + "\n").encode("utf-8")
def reject(message):
    print(f"rejected: {message}", file=sys.stderr); raise SystemExit(1)
def validate_shape(line):
    if line.strip() == "": reject("pitch is blank")
    if len(line) > MAX_LEN: reject(f"pitch runs past {MAX_LEN} characters")
    if any(ord(ch) < 32 for ch in line): reject("pitch carries a control character")
    try: line.encode("utf-8")
    except UnicodeEncodeError: reject("pitch is not UTF-8 encodable")
def validate_parts(line):
    for word in REQUIRED_PARTS:
        if word not in line: reject(f"pitch must keep {word}")
def validate_bake(line):
    for mark in BAKE_MARKS:
        if mark not in line: reject(f"pitch must keep {mark}")
    if not line.endswith("."): reject("pitch must close with a period")
def check_entry(line):
    validate_shape(line); validate_parts(line); validate_bake(line)
def emit(path):
    with open(path, "wb") as fh: fh.write(EXPECTED)
def confirm(path):
    with open(path, "rb") as fh:
        if fh.read() != EXPECTED: reject("written bytes differ from entry")
def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    emit(path); confirm(path)
if __name__ == "__main__":
    main()
