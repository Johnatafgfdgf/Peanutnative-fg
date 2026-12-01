#!/usr/bin/env python3
"""Compare display-confirmed frames from two DM_VK_PRESENT_TRACE=1 captures."""

import argparse
from contextlib import contextmanager
from io import TextIOWrapper
import math
from pathlib import Path
import re
import zipfile

SHOWN = re.compile(r"present trace shown id=(\d+) desired=\d+ actual=(\d+)")
GENERATED = 1 << 31


@contextmanager
def log_lines(path):
    if path.suffix.lower() == ".zip":
        with zipfile.ZipFile(path) as archive:
            logs = [name for name in archive.namelist() if name.lower().endswith(".log")]
            if len(logs) != 1:
                raise ValueError(f"{path}: expected exactly one .log member")
            with TextIOWrapper(archive.open(logs[0]), errors="replace") as handle:
                yield handle
    else:
        with path.open(errors="replace") as handle:
            yield handle


def confirmations(lines):
    events = {}
    for line in lines:
        matched = SHOWN.search(line)
        if not matched:
            continue
        frame_id, timestamp = map(int, matched.groups())
        if not timestamp:
            continue
        if frame_id in events and events[frame_id] != timestamp:
            raise ValueError("a present ID maps to multiple timestamps; capture one gameplay session per log")
        events[frame_id] = timestamp
    return sorted((timestamp, bool(frame_id & GENERATED)) for frame_id, timestamp in events.items())


def summary(timestamps):
    # Identical timestamps do not represent consecutive physical refresh slots.
    timestamps = sorted(set(timestamps))
    if len(timestamps) < 2:
        return None
    intervals = sorted((b - a) / 1e6 for a, b in zip(timestamps, timestamps[1:]))
    n = len(intervals)

    def slow_fps(percent):
        count = math.ceil(n * percent / 100)
        return 1000 / (sum(intervals[-count:]) / count) if n >= 100 / percent else None

    return (
        1000 * n / sum(intervals),
        *(intervals[math.ceil(n * p / 100) - 1] for p in (50, 95, 99)),
        slow_fps(1),
        slow_fps(0.1),
    )


def report(path, label, warmup, duration):
    with log_lines(path) as lines:
        events = confirmations(lines)
    if not events:
        raise ValueError(f"{path}: no driver-confirmed frames; enable DM_VK_PRESENT_TRACE=1 with display timing")
    first = events[0][0] + int(warmup * 1e9)
    last = first + int(duration * 1e9)
    if events[-1][0] < last:
        raise ValueError(f"{path}: trace ends before the requested analysis window")
    window = [(t, generated) for t, generated in events if first <= t < last]
    native = [t for t, generated in window if not generated]
    all_frames = [t for t, _ in window]
    print(f"{label}: {len(native)} native / {len(all_frames)-len(native)} generated confirmations")
    for name, times in (("Native on screen", native), ("All on screen", all_frames)):
        values = summary(times)
        if values is None:
            print(f"  {name}: insufficient samples")
            continue
        fps, p50, p95, p99, low1, low01 = values
        low1 = f"{low1:.2f}" if low1 is not None else "n/a"
        low01 = f"{low01:.2f}" if low01 is not None else "n/a"
        print(f"  {name}: {fps:.2f} FPS, P50/P95/P99 {p50:.2f}/{p95:.2f}/{p99:.2f} ms, 1%/0.1% lows {low1}/{low01} FPS")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path)
    parser.add_argument("candidate", type=Path)
    parser.add_argument("--warmup", type=float, default=10, help="seconds to exclude from both traces")
    parser.add_argument("--duration", type=float, default=60, help="seconds to compare in each trace")
    args = parser.parse_args()
    if not math.isfinite(args.warmup) or not math.isfinite(args.duration) or args.warmup < 0 or args.duration <= 0:
        parser.error("use a finite nonnegative warmup and positive duration")
    try:
        report(args.baseline, "Baseline", args.warmup, args.duration)
        report(args.candidate, "Candidate", args.warmup, args.duration)
    except (OSError, ValueError, zipfile.BadZipFile) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
