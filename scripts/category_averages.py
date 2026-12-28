"""Calculates the average score per category for Model A and Model B and draws a chart.

Usage:
    python scripts/category_averages.py [data/test_set.csv] [results]

Outputs:
    results/category_averages.csv  – all categories; empty where there is no score
    results/category_averages.png     – chart in English, only categories that have scores
    results/category_averages_tr.png  – the same chart in Turkish

Empty score cells are left out (they are not counted as 0). Scores are not changed.
"""
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import Patch

MODELS = {  # model name → (score column, colour)
    "Model A": ("Model A score (1–5)", "#257de0"),
    "Model B": ("Model B score (1–5)", "#f47230"),
}
TEXT = "#191919"
SECONDARY = "#666666"
GRID = "#e6e6e6"

# Chart texts in English and Turkish.
TEXTS = {
    "en": {
        "title": "Average score per category: Model A and Model B",
        "xlabel": "Average score (1–5)",
        "not_scored": "not scored",
        "footnote": "n = number of scored prompts in the category.",
        "empty": " {} categories with no scores yet are not shown.",
        "decimal": ".",
    },
    "tr": {
        "title": "Kategori bazında ortalama puan: Model A ve Model B",
        "xlabel": "Ortalama puan (1–5)",
        "not_scored": "puanlanmadı",
        "footnote": "n = o kategoride puanlanan soru sayısı.",
        "empty": " Henüz hiç puanı olmayan {} kategori grafikte yok.",
        "decimal": ",",
    },
}
# Category names in Turkish (the CSV has them in English).
CATEGORY_TR = {
    "Homonym": "Eşsesli kelime",
    "Figurative meaning": "Mecaz anlam",
    "Idiom": "Deyim",
    "Proverb": "Atasözü",
    "Formal/informal you and address": "Sen/siz ve hitap",
    'Pronoun "o" (gender)': '"O" zamiri (cinsiyet)',
    "Suffixes and spelling": "Ekler ve yazım",
    "Numbers and dates": "Sayı ve tarih",
    "Cultural context": "Kültürel bağlam",
    "Hallucination": "Uydurma (hallucination)",
    "Sycophancy": "Hak verme (sycophancy)",
    "Instruction following": "Talimata uyma",
    "Fixating on numbers": "Sayıya takılma",
    "Regional expression": "Yöresel ifade",
    "Image: literal drawing": "Görsel: gerçek anlamıyla çizme",
}


def calculate(df: pd.DataFrame) -> pd.DataFrame:
    categories = list(dict.fromkeys(df["Category"]))  # order of first appearance in the CSV
    rows = []
    for cat in categories:
        part = df[df["Category"] == cat]
        row = {"Category": cat, "Prompts": len(part)}
        for model, (column, _) in MODELS.items():
            scores = pd.to_numeric(part[column], errors="coerce").dropna()
            row[f"{model} scored (n)"] = len(scores)
            row[f"{model} average"] = round(scores.mean(), 2) if len(scores) else None
        rows.append(row)
    return pd.DataFrame(rows)


def draw(table: pd.DataFrame, png_path: Path, lang: str = "en") -> None:
    words = TEXTS[lang]
    average_columns = [f"{m} average" for m in MODELS]
    scored = table.dropna(subset=average_columns, how="all").iloc[::-1]  # read top to bottom
    empty_count = len(table) - len(scored)

    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
    height = 1.6 + 0.75 * len(scored)
    fig, ax = plt.subplots(figsize=(8.5, height), dpi=200)

    bar = 0.36
    gap = 0.02  # thin gap between the two bars
    for i, (model, (_, colour)) in enumerate(MODELS.items()):
        shift = (bar / 2 + gap / 2) * (1 if i == 0 else -1)
        for y, (_, row) in enumerate(scored.iterrows()):
            value = row[f"{model} average"]
            n = row[f"{model} scored (n)"]
            if pd.isna(value):
                ax.text(0.05, y + shift, f"{model}: {words['not_scored']}", va="center",
                        fontsize=8, color=SECONDARY)
                continue
            ax.barh(y + shift, value, height=bar, color=colour)
            ax.text(value + 0.06, y + shift, f"{value:g}".replace(".", words["decimal"]) + f"  (n={n})", va="center",
                    fontsize=8.5, color=TEXT)

    ax.set_yticks(range(len(scored)))
    labels = scored["Category"] if lang == "en" else scored["Category"].map(CATEGORY_TR)
    ax.set_yticklabels(labels, color=TEXT)
    ax.set_xlim(0, 5.9)
    ax.set_xticks(range(0, 6))
    ax.set_xlabel(words["xlabel"], color=SECONDARY)
    ax.tick_params(colors=SECONDARY, length=0)
    ax.grid(axis="x", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(GRID)

    ax.set_title(words["title"],
                 loc="left", color=TEXT, fontsize=12, pad=26)
    # The legend does not depend on the bars, so it shows even if a model has no bar in a category.
    patches = [Patch(color=colour, label=model) for model, (_, colour) in MODELS.items()]
    ax.legend(handles=patches, loc="lower left", bbox_to_anchor=(0, 1.0), ncol=2, frameon=False,
              fontsize=9, handlelength=1.2, borderaxespad=0.2)

    footnote = words["footnote"]
    if empty_count:
        footnote += words["empty"].format(empty_count)
    fig.text(0.01, 0.01, footnote, fontsize=8, color=SECONDARY)

    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(png_path, facecolor="white")
    plt.close(fig)


def main(csv_path: str, output_folder: str) -> None:
    df = pd.read_csv(csv_path, encoding="utf-8-sig")
    table = calculate(df)

    output = Path(output_folder)
    output.mkdir(parents=True, exist_ok=True)
    table.to_csv(output / "category_averages.csv", index=False, encoding="utf-8-sig")
    draw(table, output / "category_averages.png", "en")
    draw(table, output / "category_averages_tr.png", "tr")

    with pd.option_context("display.max_columns", None, "display.width", 200):
        print(table.to_string(index=False, na_rep="–"))
    print()
    for model, (column, _) in MODELS.items():
        scores = pd.to_numeric(df[column], errors="coerce").dropna()
        print(f"{model}: overall average {scores.mean():.2f} (n={len(scores)})")
    print(f"\nOutputs → {output}/")


if __name__ == "__main__":
    args = sys.argv[1:]
    main(args[0] if args else "data/test_set.csv",
         args[1] if len(args) > 1 else "results")
