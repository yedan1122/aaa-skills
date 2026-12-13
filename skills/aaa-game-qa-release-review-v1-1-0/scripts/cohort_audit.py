"""Audit one mature cohort of pseudonymous players from a UTF-8 CSV."""

import argparse
from collections import Counter, defaultdict
import csv
import json
import re
import sys


REQUIRED = {"player_id", "active_days", "first_branch", "completed"}


def system_columns(header):
    if not header or not REQUIRED.issubset(header):
        raise ValueError("missing required CSV header fields")
    if len({key.casefold() for key in header}) != len(header):
        raise ValueError("duplicate CSV header")
    systems = [key for key in header if key not in REQUIRED and key != "segment"]
    if not systems or any(not re.fullmatch(r"spend_[^\W_]\w*", key) for key in systems):
        raise ValueError("expected one or more spend_<system> columns and optional segment only")
    if any(key[6:].casefold() in {"total", "sum", "all", "合计", "总计"} for key in systems):
        raise ValueError("exclude totals from system columns")
    return systems


def integer(raw, field):
    if not raw.isascii() or not raw.isdecimal():
        raise ValueError(f"{field} must be a nonnegative integer")
    return int(raw)


def category(value, field):
    if not value or not value.isprintable() or value != value.strip():
        raise ValueError(f"invalid {field}")
    if value == "?" and field != "first_branch":
        raise ValueError(f"unknown {field}")
    return value


def ratio(amount, n):
    return amount / n if n else None


class Group:
    def __init__(self):
        self.completed = Counter()
        self.cells = Counter()
        self.breadth = Counter()
        self.net = Counter()
        self.buyers = Counter()
        self.positive = []

    def add(self, completed, high, spend):
        self.completed[completed] += 1
        breadth = sum(value > 0 for value in spend.values())
        if breadth:
            self.positive.append(sum(spend.values()))
        self.breadth[breadth] += 1
        self.cells[high, breadth > 0] += 1
        for key, value in spend.items():
            self.net[key] += value
            self.buyers[key] += value > 0

    def report(self):
        n = sum(self.completed.values())
        yes, no, unknown = (self.completed[key] for key in "10?")
        payers = n - self.breadth[0]
        net = sum(self.net.values())
        ordered = sorted(self.positive)
        top_n = (payers + 99) // 100
        tail = {
            "p50_cents": ordered[(payers * 50 - 1) // 100] if payers else None,
            "p90_cents": ordered[(payers * 90 - 1) // 100] if payers else None,
            "p99_cents": ordered[(payers * 99 - 1) // 100] if payers else None,
            "top_1pct_count": top_n,
            "top_1pct_share": ratio(sum(ordered[payers - top_n:]), net),
        }
        return {
            "players": n,
            "completion": {
                "independent": yes, "not_independent": no, "unknown": unknown,
                "known_rate": ratio(yes, yes + no),
                "lower": ratio(yes, n), "upper": ratio(yes + unknown, n),
            },
            "engagement": {
                "high_paying": self.cells[True, True], "high_zero": self.cells[True, False],
                "low_paying": self.cells[False, True], "low_zero": self.cells[False, False],
            },
            "net_cents": net, "payers": payers, "payer_rate": ratio(payers, n),
            "arpu_cents": ratio(net, n), "arppu_cents": ratio(net, payers),
            "positive_spend": tail,
            "systems": {
                key: {
                    "net_cents": amount, "buyers": self.buyers[key],
                    "buyer_rate": ratio(self.buyers[key], n),
                    "per_player_cents": ratio(amount, n),
                    "per_buyer_cents": ratio(amount, self.buyers[key]),
                }
                for key, amount in self.net.items()
            },
            "breadth_counts": [self.breadth[i] for i in range(len(self.net) + 1)],
            "all_systems_rate": ratio(self.breadth[len(self.net)], n),
            "all_systems_payer_rate": ratio(self.breadth[len(self.net)], payers),
        }


class Cohort:
    def __init__(self):
        self.overall = Group()
        self.branches = defaultdict(Group)

    def add(self, branch, completed, high, spend):
        self.overall.add(completed, high, spend)
        self.branches[branch].add(completed, high, spend)

    def report(self):
        return {
            "overall": self.overall.report(),
            "by_first_branch": {key: group.report() for key, group in self.branches.items()},
        }


def audit(path, active_days, window_days):
    if not 1 <= active_days <= window_days:
        raise ValueError("require 1 <= --active-days <= --window-days")
    cohort = Cohort()
    segments = defaultdict(Cohort)
    seen = set()
    with open(path, encoding="utf-8-sig", newline="") as source:
        rows = csv.reader(source, strict=True)
        header = next(rows, None)
        systems = system_columns(header)
        for values in rows:
            try:
                if len(values) != len(header):
                    raise ValueError("wrong field count")
                row = dict(zip(header, values))
                player = category(row["player_id"], "player_id")
                if player in seen:
                    raise ValueError("duplicate player_id")
                seen.add(player)
                days = integer(row["active_days"], "active_days")
                if days > window_days:
                    raise ValueError("active_days outside window")
                branch = category(row["first_branch"], "first_branch")
                completed = row["completed"]
                if completed not in ("1", "0", "?"):
                    raise ValueError("completed must be 1, 0 or ?")
                spend = {key: integer(row[key], "spend") for key in systems}
                if "segment" in row:
                    segment = category(row["segment"], "segment")
                    segments[segment].add(branch, completed, days >= active_days, spend)
                cohort.add(branch, completed, days >= active_days, spend)
            except ValueError as exc:
                raise ValueError(f"line {rows.line_num}: {exc}") from None
    if not seen:
        raise ValueError("expected at least one player")
    result = {"window_days": window_days, "active_days_threshold": active_days, **cohort.report()}
    if segments:
        result["by_segment"] = {key: group.report() for key, group in segments.items()}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("players", help="one CSV row per player, including non-payers")
    parser.add_argument("--active-days", required=True, help="inclusive high activity threshold")
    parser.add_argument("--window-days", required=True, help="full observation window per player")
    args = parser.parse_args()
    try:
        data = audit(args.players, integer(args.active_days, "--active-days"),
                     integer(args.window_days, "--window-days"))
        output = json.dumps(data, allow_nan=False, ensure_ascii=False)
    except (OSError, UnicodeError, csv.Error):
        parser.error("cannot read UTF-8 CSV or malformed CSV")
    except OverflowError:
        parser.error("amount too large for a ratio")
    except ValueError as exc:
        parser.error(str(exc))
    sys.stdout.buffer.write((output + '\n').encode('utf-8'))


if __name__ == "__main__":
    main()
