
"""Export des résultats vers des fichiers CSV et JSON."""

import json
import shutil
from pathlib import Path
import pandas as pd

from etl.config import CLEANED_DIR, JSON_DIR, WEB_DATA_DIR


def ensure_output_dirs() -> None:
    CLEANED_DIR.mkdir(parents=True, exist_ok=True)
    JSON_DIR.mkdir(parents=True, exist_ok=True)
    WEB_DATA_DIR.mkdir(parents=True, exist_ok=True)


def export_csv(df: pd.DataFrame, filename: str) -> None:
    ensure_output_dirs()
    df.to_csv(CLEANED_DIR / filename, index=False, encoding="utf-8")


def export_json(data: object, filename: str) -> None:
    ensure_output_dirs()
    target = JSON_DIR / filename
    with target.open("w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
    shutil.copy(target, WEB_DATA_DIR / filename)
