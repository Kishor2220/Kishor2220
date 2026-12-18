"""Drive Sentinel teaching example. No webcam, biometrics or real test records."""
from bisect import bisect_left


def nearest(timestamps, event_ms, tolerance_ms=50):
    """Find the nearest frame in a sorted, shared-clock stream. Prefer earlier ties."""
    i = bisect_left(timestamps, event_ms)
    candidates = timestamps[max(0, i - 1):i + 1]
    if not candidates:
        return None
    t = min(candidates, key=lambda x: (abs(x - event_ms), x))
    return t if abs(t - event_ms) <= tolerance_ms else None


def main():
    cameras = {"Driver": [967, 1001, 1034, 1967, 2000],
               "Cabin": [947, 981, 1015, 1048]}
    for label, event in [("Brake", 1010), ("Clutch", 1995)]:
        print(f"{label} at {event} ms")
        for name, frames in cameras.items():
            t = nearest(frames, event)
            result = "No frame within 50 ms" if t is None else f"{t} ms ({t-event:+d} ms)"
            print(f"  {name:<8} {result}")


if __name__ == "__main__":
    main()
