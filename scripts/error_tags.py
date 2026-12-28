"""Counts the [tag] marks in the 'Note' column.

Usage:
    python scripts/error_tags.py [data/test_set.csv] [results]

Following the scoring guide, the rater tags some notes:
[Turkish error], [Wrong language]. A tag is written at the start of a row's Note.
The Note text says which model the tag is about; the tag itself does not.
"""
import re
import sys
from pathlib import Path

import pandas as pd

TAG = re.compile(r"^\s*\[([^\]]+)\]")  # only a tag at the start of the Note


def main(csv_path: str, output_folder: str) -> None:
    df = pd.read_csv(csv_path, encoding="utf-8-sig")
    notes = df["Note"].fillna("")
    rows = []
    for no, note in zip(df["No"], notes):
        match = TAG.match(note)
        if match:
            rows.append({"Tag": match.group(1), "No": int(no)})
    tags = pd.DataFrame(rows, columns=["Tag", "No"])

    summary = (tags.groupby("Tag")["No"]
               .agg(Rows="count", Prompts=lambda s: ", ".join(map(str, sorted(s))))
               .reset_index()
               .sort_values("Rows", ascending=False))

    output = Path(output_folder)
    output.mkdir(parents=True, exist_ok=True)
    summary.to_csv(output / "error_tags.csv", index=False, encoding="utf-8-sig")

    print(summary.to_string(index=False))
    print(f"\nRows with a note: {(notes.str.strip() != '').sum()} / {len(df)}")
    print(f"Output → {output / 'error_tags.csv'}")


if __name__ == "__main__":
    args = sys.argv[1:]
    main(args[0] if args else "data/test_set.csv",
         args[1] if len(args) > 1 else "results")
