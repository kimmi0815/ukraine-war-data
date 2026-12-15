"""Validate the tables in this folder or a repository checkout (standard Python)."""
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parent
catalog = json.loads((root / "catalog.json").read_text(encoding="utf-8"))
checked = 0
for group in {item["group"] for item in catalog.values()}:
    for ext in ("csv", "parquet"):
        batch = [key for key, item in catalog.items() if item["group"] == group]
        for folder in (root, root / "data"):
            paths = [folder / f"{key}.{ext}" for key in batch]
            if not any(p.is_file() for p in paths):
                continue
            for path in paths:
                actual = hashlib.sha256(path.read_bytes()).hexdigest()
                if actual != catalog[path.stem][ext + "_sha256"]:
                    raise SystemExit(f"Hash mismatch: {path.name}")
                checked += 1
if not checked:
    raise SystemExit("No tables found")
print(f"Verified {checked} files")
