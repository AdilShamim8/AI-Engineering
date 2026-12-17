"""Lab 3 fixture generator — deterministic data with two planted leak types.

No randomness beyond a fixed seed; the same 300 rows come out every run.
"""

def make_rows(n_users=30, tickets_per_user=10, seed=7):
    """Tickets grouped by user. Label correlates with a USER-level trait.

    Leak type 1 (grouped-structure leak): random splits slice users across
    sides, so the model memorizes users, not the task.
    Leak type 2 (time-travel leak): `days_open` and `feature` carry future
    information; `safe_feature` is the legitimate signal.
    """
    rows = []
    day = 0
    for u in range(n_users):
        urgent_user = (u % 3 == 0)          # 1/3 of users are "urgent-prone"
        for t in range(tickets_per_user):
            day += 1
            label = 1 if urgent_user else 0
            # safe_feature: knowable at intake, weakly correlated with label
            safe_feature = 0.5 + (0.25 if urgent_user else 0.0) + ((u + t) % 7) * 0.01
            # feature: strongly separates labels but encodes post-hoc info
            feature = 1.0 + (2.0 if urgent_user else 0.0) + ((t % 5) * 0.05)
            days_open = 0.4 if urgent_user else 4.0   # future knowledge
            rows.append(dict(
                user=f"user_{u}",
                day=day,
                feature=feature,
                safe_feature=safe_feature,
                days_open=days_open,
                label=label,
            ))
    return rows
