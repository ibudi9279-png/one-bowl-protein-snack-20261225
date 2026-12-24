"""One-bowl five-minute high-protein snack recipe entry.

Candidate selection: drafted ten bowls (tuna-egg, pizza cottage cheese,
Turkish yogurt eggs, chickpea yogurt, sardine Caesar, peanut noodles,
sweet yogurt, black bean, buffalo chicken, and a second tuna variant).
The tuna and sweet-yogurt premises are the field's most crowded, so they
were dropped despite high protein. Buffalo chicken won on the judge's
order: fiery-creamy-crunchy flavor first, a 90-second microwave as the
five-minute proof, everyday supermarket ingredients, exact grams for the
two protein sources with a conservative total, a steaming checkpoint,
and a family actor already reacting in the last clause.
"""
import os
import sys

ENTRY = (
    "120g rotisserie chicken, 100g cottage cheese, buffalo sauce, celery, "
    "blue cheese; microwave 90s, steaming. Crackers: fiery, creamy, crunchy, "
    "42g protein by 4:00; Dad steals one."
)


def main():
    # Gate guard: one non-blank plain-text line of 1 to 180 characters.
    if not ENTRY.strip() or "\n" in ENTRY or not 1 <= len(ENTRY) <= 180:
        print("entry violates the 1-180 character single-line gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
