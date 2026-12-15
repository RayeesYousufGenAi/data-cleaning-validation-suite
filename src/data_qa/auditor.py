"""Tabular data cleaning & anomaly validation suite (nulls, duplicates, Z-score outliers)."""

from __future__ import annotations

import math


def audit_tabular_records(rows: list[dict], required_fields: list[str], numeric_field: str | None = None) -> dict:
    if not rows:
        raise ValueError("Dataset cannot be empty")
    missing_counts = {f: 0 for f in required_fields}
    seen_ids: set[str] = set()
    duplicate_ids: list[str] = []
    nums: list[float] = []

    for row in rows:
        for f in required_fields:
            if row.get(f) in (None, ""):
                missing_counts[f] += 1
        rid = str(row.get("id", ""))
        if rid:
            if rid in seen_ids:
                duplicate_ids.append(rid)
            seen_ids.add(rid)
        if numeric_field and isinstance(row.get(numeric_field), (int, float)):
            nums.append(float(row[numeric_field]))

    outliers: list[float] = []
    if len(nums) >= 3:
        mean = sum(nums) / len(nums)
        std = math.sqrt(sum((x - mean) ** 2 for x in nums) / len(nums))
        if std > 0:
            outliers = [x for x in nums if abs(x - mean) / std > 2.0]

    return {
        "row_count": len(rows),
        "missing_counts": missing_counts,
        "duplicate_ids": duplicate_ids,
        "outliers": outliers,
        "clean": sum(missing_counts.values()) == 0 and not duplicate_ids and not outliers,
    }
