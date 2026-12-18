"""Compare already-verified claim cutoff instants; never infer a chain policy."""
from argparse import ArgumentParser
from datetime import datetime, timedelta, timezone
from json import dumps
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


def instant(text):
    value = datetime.fromisoformat(text)
    if value.tzinfo is None or value.utcoffset() is None:
        raise ValueError("Use a timestamp with an explicit UTC offset.")
    return value.astimezone(timezone.utc)


def cutoffs(start, window, arrival=None, lead=None, checked_in=None, trigger=None):
    if (arrival is None) != (lead is None):
        raise ValueError("Provide both arrival and lead hours, or neither.")
    if window <= 0 or (lead is not None and lead < 0) or (trigger is not None and trigger < 0):
        raise ValueError("The filing window must be positive; lead and trigger must be nonnegative.")
    start = instant(start)
    deadlines = {"booking_window": start + timedelta(hours=window)}
    if arrival is not None:
        deadlines["arrival_cutoff"] = instant(arrival) - timedelta(hours=lead)
    if checked_in is not None:
        deadlines["actual_check_in"] = instant(checked_in)
    deadline = min(deadlines.values())
    trigger_at = None if trigger is None else start + timedelta(minutes=trigger)
    return deadlines, deadline, trigger_at, trigger_at is not None and trigger_at < deadline


def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument("--start", required=True, help="Policy-defined booking or confirmation timestamp")
    p.add_argument("--window-hours", required=True, type=int)
    p.add_argument("--arrival", help="Policy-defined scheduled arrival or check-in with offset")
    p.add_argument("--before-arrival-hours", type=int)
    p.add_argument("--actual-check-in", help="Use only for policies that close at actual check-in")
    p.add_argument("--trigger-minutes", type=int, help="Optional separately authorized offset, not permission to file")
    p.add_argument("--display-zone", default="UTC", help="IANA time zone, e.g. Asia/Taipei")
    args = p.parse_args()
    try:
        windows, end, trigger, fits = cutoffs(
            args.start, args.window_hours, args.arrival, args.before_arrival_hours,
            args.actual_check_in, args.trigger_minutes,
        )
        zone = ZoneInfo(args.display_zone)
    except (ValueError, OverflowError, ZoneInfoNotFoundError) as exc:
        p.error(str(exc))
    print(dumps({
        "cutoffs_utc": {name: t.isoformat() for name, t in windows.items()},
        "deadline_utc": end.isoformat(),
        "deadline_local": end.astimezone(zone).isoformat(),
        "trigger_utc": trigger.isoformat() if trigger else None,
        "trigger_strictly_before_deadline": fits if trigger else None,
    }, indent=2))


if __name__ == "__main__":
    main()
