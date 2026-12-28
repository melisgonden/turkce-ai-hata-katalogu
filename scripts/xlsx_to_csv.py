"""Turns the 'Test Seti' sheet of the Excel workbook into an anonymised Turkish CSV.

Usage:
    python scripts/xlsx_to_csv.py "Türkçe AI Hata Kataloğu (2).xlsx" data/test_set_tr.csv

- Does not touch the scores; after writing, checks that they are the same as in Excel.
- Replaces the brand, product and user names in anonim.json with placeholders.
- Replaces the real model names with "Model A" and "Model B" (with Turkish suffix harmony);
  the model mapping is also in anonim.json.
- Drops columns that are completely empty.

The output is the Turkish source file. data/test_set.csv is its English
translation (column names, categories, "what it tests", source and notes); if you
change the Turkish file, update the English file too.
"""
import json
import re
import sys
from pathlib import Path

import pandas as pd

SHEET = "Test Seti"
# Score columns end with this text in the workbook (e.g. "<model> puan (1–5)").
SCORE_SUFFIX = "puan (1–5)"

# Real name → placeholder mapping. It is kept in a local file that is not in the
# repository (anonim.json, listed in .gitignore). Example:
#   {"Real Brand": "[Marka]",
#    "_models": {"<real model 1>": "Model A", "<real model 2>": "Model B"}}
# Write longer phrases first, so that a short name inside a long one is replaced correctly.
ANONYMISATION_FILE = Path(__file__).resolve().parent.parent / "anonim.json"
ANONYMISATION = (json.loads(ANONYMISATION_FILE.read_text(encoding="utf-8"))
                 if ANONYMISATION_FILE.exists() else {})
# Real model name → "Model A" / "Model B" (under the "_models" key in anonim.json).
MODEL_NAMES = ANONYMISATION.pop("_models", {})

# The placeholder may need other suffix vowels than the real name. "Model A" ends in a
# back vowel (a) and "Model B" (read "be") in a front vowel (e). If the real name ends in
# the other kind of vowel, the vowels of the Turkish suffix after the apostrophe are
# flipped: 'nin ↔ 'nın, 'de ↔ 'da.
FRONT, BACK = set("eiöü"), set("aıou")
FLIP_VOWELS = str.maketrans("ıiaeuüoö", "iıeaüuöo")
# A name that ends in a capital letter (Model A, an acronym) is read by the letter's name:
# a vowel as itself, a consonant with "e" (be, ce, pe, te …).
VOWEL_LETTERS = {"A": "a", "E": "e", "I": "ı", "İ": "i", "O": "o", "Ö": "ö", "U": "u", "Ü": "ü"}


def last_vowel(word: str) -> str:
    """The last vowel heard when the word is read."""
    if word[-1].isupper():
        return VOWEL_LETTERS.get(word[-1], "e")
    vowels = [ch for ch in word.lower() if ch in FRONT | BACK]
    return vowels[-1] if vowels else "e"


def replace_models(value):
    if not isinstance(value, str):
        return value
    for real, placeholder in MODEL_NAMES.items():
        flip = (last_vowel(real) in FRONT) != (last_vowel(placeholder) in FRONT)

        def swap(match, placeholder=placeholder, flip=flip):
            suffix = match.group(1)
            if not suffix:
                return placeholder
            body = suffix[1:].translate(FLIP_VOWELS) if flip else suffix[1:]
            return placeholder + "'" + body
        value = re.sub(re.escape(real) + r"('[a-zçğıöşü]+)?", swap, value)
    return value


def anonymise(value):
    if not isinstance(value, str):
        return value
    for real, placeholder in ANONYMISATION.items():
        value = value.replace(real, placeholder)
    return replace_models(value)


def full_text(df: pd.DataFrame) -> str:
    """The untruncated text of all cells."""
    return "\n".join(v for v in df.values.ravel() if isinstance(v, str))


def main(xlsx_path: str, csv_path: str) -> None:
    if not ANONYMISATION or not MODEL_NAMES:
        sys.exit(f"Anonymisation mapping (with a \"_models\" key) not found: {ANONYMISATION_FILE}")
    raw = pd.read_excel(xlsx_path, sheet_name=SHEET, dtype=object)
    score_columns = [c for c in raw.columns if str(c).endswith(SCORE_SUFFIX)]
    df = raw.dropna(axis=1, how="all")  # empty columns (e.g. a second 'Not')
    df = df.dropna(axis=0, how="all")
    dropped = [c for c in raw.columns if c not in df.columns]

    # Anonymise only the text columns; do not touch the score columns.
    text_columns = [c for c in df.columns if c not in score_columns]
    df[text_columns] = df[text_columns].map(anonymise)
    df = df.rename(columns=replace_models)

    Path(csv_path).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(csv_path, index=False, encoding="utf-8-sig")

    # --- Checks ---
    back = pd.read_csv(csv_path, encoding="utf-8-sig")
    # Scores must be the same row by row (empty cells in the same places too).
    for column in score_columns:
        original = pd.to_numeric(raw.loc[df.index, column], errors="coerce").reset_index(drop=True)
        in_csv = pd.to_numeric(back[replace_models(column)], errors="coerce")
        assert original.equals(in_csv), f"{column}: scores have changed!"
    # Every name in the mapping must really be in the raw text; if not, it is
    # misspelled and that name may have stayed in the file without being replaced.
    raw_text = full_text(raw)
    not_found = [name for name in ANONYMISATION if name not in raw_text]
    assert not not_found, f"Name in the mapping not found in Excel (check the spelling): {not_found}"
    left = [name for name in list(ANONYMISATION) + list(MODEL_NAMES) if name in full_text(back)]
    assert not left, f"Names that were not anonymised: {left}"

    print(f"{len(back)} rows, {len(back.columns)} columns written → {csv_path}")
    print(f"Dropped empty columns: {dropped or 'none'}")
    for column in score_columns:
        print(f"{replace_models(column)}: {back[replace_models(column)].notna().sum()} scores, same as Excel ✓")
    print(f"Anonymisation check ✓ ({len(ANONYMISATION)} mappings found and replaced, model names replaced)")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
