"""
Сохранение данных в файлы CSV и JSON.
Принимает имена колонок и записи, возвращает результат сохранения.
"""
import csv
import json
from pathlib import Path

def _ensure_parent(path):
    """Создаёт родительскую папку файла, если её нет."""
    parent = Path(path).parent
    if str(parent) not in ("", "."):
        parent.mkdir(parents=True, exist_ok=True)

def save_csv(path, field_names, rows):
    """Сохраняет записи в CSV-файл.

    Принимает:
        path: путь к файлу, папка создаётся сама.
        field_names: имена колонок.
        rows: список записей.

    Возвращает:
        tuple[bool, str]: успех и сообщение.
    """
    try:
        if not rows:
            return (False, "Нет данных для сохранения.")
        path = str(path).strip()
        if not path:
            return (False, "Файл не указан.")
        _ensure_parent(path)
        with open(path, "w", newline="", encoding="utf-8-sig") as f:
            writer = csv.DictWriter(f, fieldnames=field_names, extrasaction="ignore")
            writer.writeheader()
            writer.writerows(rows)
        return (True, f"Сохранено записей: {len(rows)} → {path}")
    except OSError as e:
        return (False, f"Не удалось сохранить: {e}")

def save_json(path, field_names, rows):
    """Сохраняет записи в JSON-файл.

    Принимает:
        path: путь к файлу, папка создаётся сама.
        field_names: имена колонок.
        rows: список записей.

    Возвращает:
        tuple[bool, str]: успех и сообщение.
    """
    try:
        if not rows:
            return (False, "Нет данных для сохранения.")
        path = str(path).strip()
        if not path:
            return (False, "Файл не указан.")
        _ensure_parent(path)
        with open(path, "w", encoding="utf-8") as f:
            payload = {
                "fields": field_names,
                "count": len(rows),
                "rows": rows
            }
            json.dump(payload, f, ensure_ascii=False, indent=2)
            
        return (True, f"Сохранено записей: {len(rows)} → {path}")
    except OSError as e:
        return (False, f"Не удалось сохранить: {e}")