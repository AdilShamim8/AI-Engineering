"""Lab 3 starter — build a split protocol that does not leak.

The fixture reproduces a classic 99%-offline / 62%-production failure.
"""
import random


def split_random(rows, test_frac=0.3, seed=42):
    """Shuffle rows and slice — the LEAKY baseline. Implemented for you."""
    rng = random.Random(seed)
    rows = list(rows)
    rng.shuffle(rows)
    cut = int(len(rows) * test_frac)
    return rows[:cut], rows[cut:]


def split_grouped(rows, group_key, test_frac=0.3, seed=42):
    """Group-aware split: rows sharing a group_key land in ONE side only.

    Args:
        rows: list of dicts, each with the group key present.
        group_key: the field to split by (e.g. 'user', 'doc_id').
    Returns:
        (test_rows, train_rows)
    """
    raise NotImplementedError


def split_by_time(rows, time_key, test_frac=0.3):
    """Temporal split: sort by time_key ascending; the LAST fraction is test.

    The model is always tested on the future. Returns (test_rows, train_rows).
    """
    raise NotImplementedError


def find_leaky_feature(row, decision_time, available_at):
    """Return the list of this row's features that are NOT knowable at
    decision_time — the time-travel audit.

    Args:
        row: dict of feature name -> value.
        decision_time: when the model will run.
        available_at: dict feature name -> the time that feature exists.
    """
    raise NotImplementedError


def eval_with_pipeline(rows, test_frac=0.3, seed=42):
    """Fit the trivial 'feature' model on train only and evaluate on test.

    The model: predict label = (row['feature'] > train_median). Score = accuracy.
    A CORRECT implementation fits the median on train rows only.
    Returns (accuracy, train_median).
    """
    raise NotImplementedError
