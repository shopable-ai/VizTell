#!/usr/bin/env python3
"""Reproduce the frozen call cohort and the deterministic queue examples."""

import argparse
from collections import Counter
from hashlib import sha256
from heapq import heapreplace
import json
from pathlib import Path
from statistics import mean
from zipfile import ZipFile


ARCHIVE_HASH = "8b14fdc9e0d0bbead85575069aeea75991b9839a0ac2601f3f5b0b6b77b5094b"
MEMBER_HASH = "20df9fc55b894fd8695540e5060e0ed74dc0c6c7ad596d4a97113932e2483511"
HEADER = (
    "vru+line call_id customer_id priority type date vru_entry vru_exit vru_time "
    "q_start q_exit q_time outcome ser_start ser_exit ser_time server"
).split()
DATE = "991101"
START, END = 10 * 3600, 11 * 3600


def seconds(clock):
    hour, minute, second = map(int, clock.split(":"))
    return hour * 3600 + minute * 60 + second


def clock_label(second):
    hour, remainder = divmod(second, 3600)
    minute, second = divmod(remainder, 60)
    return f"{hour:02d}:{minute:02d}:{second:02d}"


def describe(values):
    ordered = sorted(values)
    n = len(ordered)
    return {
        "n": n,
        "mean_s": round(mean(ordered), 3),
        "min_s": ordered[0],
        "p50_s": ordered[(50 * n + 99) // 100 - 1],
        "p90_s": ordered[(90 * n + 99) // 100 - 1],
        "max_s": ordered[-1],
    }


def read_archive(archive_path):
    if sha256(archive_path.read_bytes()).hexdigest() != ARCHIVE_HASH:
        raise SystemExit("ZIP SHA-256 mismatch. Use the pinned Technion archive.")
    with ZipFile(archive_path) as archive:
        member = archive.read("november.txt")
    if sha256(member).hexdigest() != MEMBER_HASH:
        raise SystemExit("november.txt SHA-256 mismatch.")
    header, *lines = member.decode("ascii").splitlines()
    fields = [line.split() for line in lines if line.strip()]
    if header.split() != HEADER or any(len(row) != len(HEADER) for row in fields):
        raise SystemExit("Invalid November data schema.")
    return [dict(zip(HEADER, row)) for row in fields]


def real_window(rows):
    window = [
        row for row in rows
        if row["date"] == DATE and START <= seconds(row["vru_exit"]) < END
    ]
    ps = [row for row in window if row["type"] == "PS"]
    calls = [row for row in ps if row["outcome"] != "PHANTOM"]
    served, abandoned, served_queued = [], [], []
    service_times, timestamp_waits = [], []
    queue_exit_to_service_start = Counter()
    direct_start_from_vru_exit = Counter()
    priority_counts = {"0": Counter(), "1": Counter(), "2": Counter()}
    priority_waits = {"0": [], "1": [], "2": []}
    after_window = Counter()

    for row in calls:
        arrival = seconds(row["vru_exit"])
        queue_start = seconds(row["q_start"])
        queue_exit = seconds(row["q_exit"])
        queue_time = int(row["q_time"])
        service_start = seconds(row["ser_start"])
        service_exit = seconds(row["ser_exit"])
        service_time = int(row["ser_time"])
        priority = row["priority"]
        outcome = row["outcome"]
        priority_counts[priority][outcome] += 1

        if queue_start:
            if not (queue_start == arrival <= queue_exit and queue_time == queue_exit - queue_start):
                raise SystemExit("Queue timestamps disagree with the frozen cohort contract.")
        elif queue_exit or queue_time or outcome != "AGENT":
            raise SystemExit("Unclassified queue event in the frozen cohort.")

        if outcome == "HANG" and service_start == service_exit == service_time == 0:
            abandoned.append(queue_time)
            after_window["abandoned"] += queue_exit >= END
        elif outcome == "AGENT" and 0 < service_start <= service_exit and service_time == service_exit - service_start:
            served.append(queue_time)
            service_times.append(service_time)
            priority_waits[priority].append(queue_time)
            after_window["service_started"] += service_start >= END
            after_window["service_completed"] += service_exit >= END
            if queue_start:
                served_queued.append(queue_time)
                timestamp_waits.append(service_start - arrival)
                queue_exit_to_service_start[service_start - queue_exit] += 1
            else:
                timestamp_waits.append(0)
                direct_start_from_vru_exit[service_start - arrival] += 1
        else:
            raise SystemExit("Unclassified service event in the frozen cohort.")

    bins = []
    for begin in range(START, END, 900):
        observed = [
            row for row in window
            if begin <= seconds(row["vru_exit"]) < begin + 900 and row["outcome"] != "PHANTOM"
        ]
        bins.append({
            "start_local": clock_label(begin),
            "PS": sum(row["type"] == "PS" for row in observed),
            "non_IN": sum(row["type"] != "IN" for row in observed),
            "all_types": len(observed),
        })

    thresholds = []
    for cutoff in (60, 120, 300):
        served_by = sum(wait <= cutoff for wait in served)
        hang_by = sum(wait <= cutoff for wait in abandoned)
        thresholds.append({
            "elapsed_s": cutoff,
            "served_by_queue_clock": served_by,
            "served_by_service_clock": sum(wait <= cutoff for wait in timestamp_waits),
            "abandoned_by": hang_by,
            "still_waiting_by_queue_clock": len(calls) - served_by - hang_by,
        })

    return {
        "archive_sha256": ARCHIVE_HASH,
        "november_txt_sha256": MEMBER_HASH,
        "month_rows": len(rows),
        "month_distinct_call_id": len({row["call_id"] for row in rows}),
        "month_distinct_vru_line_and_call_id": len({(row["vru+line"], row["call_id"]) for row in rows}),
        "arrival_window_local": ["1999-11-01 " + clock_label(begin) for begin in (START, END)],
        "PS_records_before_phantom_exclusion": len(ps),
        "PS_phantom_excluded": len(ps) - len(calls),
        "PS_arrivals": len(calls),
        "PS_direct_to_agent": len(served) - len(served_queued),
        "served_queue_wait": describe(served),
        "served_after_queue_wait": describe(served_queued),
        "abandoned_queue_wait": describe(abandoned),
        "all_time_to_queue_exit_or_direct_service": describe(served + abandoned),
        "served_wait_using_service_start_and_direct_zero": describe(timestamp_waits),
        "logged_service_duration": describe(service_times),
        "queue_exit_to_service_start_s": dict(sorted(queue_exit_to_service_start.items())),
        "vru_exit_to_direct_service_start_s": dict(sorted(direct_start_from_vru_exit.items())),
        "terminal_events_at_or_after_window_end": dict(after_window),
        "by_priority_code": {
            code: {
                "served": priority_counts[code]["AGENT"],
                "abandoned": priority_counts[code]["HANG"],
                "served_queue_wait_p50_s": describe(waits)["p50_s"],
                "served_queue_wait_p90_s": describe(waits)["p90_s"],
            }
            for code, waits in priority_waits.items()
        },
        "arrival_bins_15_min": bins,
        "outcomes_by_time_since_arrival": thresholds,
    }


def schedule(arrivals, durations, servers=1, boosts=None):
    """Dispatch only among jobs that have arrived. Service is never interrupted."""
    if boosts is None:
        boosts = [0] * len(arrivals)
    free_at = [0] * servers
    remaining = list(range(len(arrivals)))
    waits = [0] * len(arrivals)
    while remaining:
        next_arrival = min(arrivals[index] for index in remaining)
        start = max(free_at[0], next_arrival)
        index = min(
            (index for index in remaining if arrivals[index] <= start),
            key=lambda index: (arrivals[index] - boosts[index], arrivals[index], index),
        )
        waits[index] = start - arrivals[index]
        heapreplace(free_at, start + durations[index])
        remaining.remove(index)
    return waits


def synthetic_examples():
    regular = [0, 600, 1200, 1800, 2400, 3000]
    clustered = [0, 0, 0, 1800, 1800, 1800]
    constant = [480] * 6
    variable = [1080, 120, 1080, 120, 360, 120]
    comparison = {}
    for case, arrivals, durations, servers in (
        ("regular_base", regular, constant, 1),
        ("clustered", clustered, constant, 1),
        ("variable_service", regular, variable, 1),
        ("clustered_two_servers", clustered, constant, 2),
    ):
        waits = schedule(arrivals, durations, servers)
        comparison[case] = {
            "arrivals_s": arrivals,
            "service_s": durations,
            "capacity_agent_s": servers * 3600,
            "workload_agent_s": sum(durations),
            "workload_over_capacity": sum(durations) / (servers * 3600),
            "wait_s": waits,
            "mean_wait_s": round(mean(waits), 3),
        }
    arrivals = [0, 60, 120, 125]
    durations = [480] * 4
    fcfs_waits = schedule(arrivals, durations)
    priority_waits = schedule(arrivals, durations, boosts=[0, 0, 0, 90])
    return {
        "sixty_minute_examples": comparison,
        "priority_example": {
            "order_in_result": ["L1", "L2", "L3", "H"],
            "arrivals_s": arrivals,
            "service_s": durations,
            "H_priority_advance_s": 90,
            "fcfs_wait_s": fcfs_waits,
            "priority_wait_s": priority_waits,
            "mean_wait_s_both": mean(fcfs_waits),
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="path to pinned NovemberTxt.ZIP")
    args = parser.parse_args()
    result = {
        "real": real_window(read_archive(args.archive)),
        "synthetic": synthetic_examples(),
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
