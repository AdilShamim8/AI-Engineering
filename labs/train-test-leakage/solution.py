"""Lab 3 reference solution — non-leaking splits and the time-travel audit."""
import random


def split_random(rows, test_frac=0.3, seed=42):
    rng = random.Random(seed)
    rows = list(rows)
    rng.shuffle(rows)
    cut = int(len(rows) * test_frac)
    return rows[:cut], rows[cut:]


def split_grouped(rows, group_key, test_frac=0.3, seed=42):
    groups = sorted({r[group_key] for r in rows})
    rng = random.Random(seed)
    rng.shuffle(groups)
    cut = int(len(groups) * test_frac)
    test_groups = set(groups[:cut])
    test = [r for r in rows if r[group_key] in test_groups]
    train = [r for r in rows if r[group_key] not in test_groups]
    return test, train


def split_by_time(rows, time_key, test_frac=0.3):
    rows = sorted(rows, key=lambda r: r[time_key])
    cut = int(len(rows) * (1 - test_frac))
    return rows[cut:], rows[:cut]


def find_leaky_feature(row, decision_time, available_at):
    return [name for name, value in row.items()
            if name in available_at and available_at[name] > decision_time]


def eval_with_pipeline(rows, test_frac=0.3, seed=42):
    train, test = [], []  # decided by caller-side split in tests; here: random
    test_rows, train_rows = split_random(rows, test_frac, seed)
    values = sorted(r["feature"] for r in train_rows)
    n = len(values)
    median = values[n // 2] if n % 2 else (values[n // 2 - 1] + values[n // 2]) / 2
    hits = sum(1 for r in test_rows if (r["feature"] > median) == (r["label"] == 1))
    return hits / len(test_rows), median
