# Two Python demos with synthetic data

Run these commands from the repository root with Python 3.11 or later. Both examples use the standard library and work offline. They demonstrate individual parts of larger project repositories: [ReturnIQ-360](https://github.com/Kishor2220/ReturnIQ-360-Analytics) and [Drive Sentinel](https://github.com/Kishor2220/drive-sentinel).

```sh
git clone https://github.com/Kishor2220/Kishor2220.git
cd Kishor2220
python examples/demo.py
python examples/sync.py
python -m unittest discover -s examples
```

## ReturnIQ-360 · What makes a return eligible?

[Python](./demo.py) · [SQL](./eligible.sql)

Order 1042 has two delivered items. Item 1 already has a return. The query matches the order and item IDs together so item 2 stays eligible. Once Python records that return, a second pass finds no eligible items. A composite primary key also prevents duplicate inserts.

![Output of the Python and SQLite demo. Item 2 costs 30 Brazilian reais to handle and the second pass finds no eligible items.](../assets/demo.gif)

**Try it.** Change the status of order 1043 from `in transit` to `delivered` in demo.py and run it again. The second pass will select that item. Each run starts with a fresh in-memory SQLite database.

## Drive Sentinel · What if one camera drops out?

[Python](./sync.py) · [Tests](./test_demos.py)

The example assumes both cameras already use the same clock. A binary search locates the nearest frames before and after a simulated pedal event. A tie goes to the earlier frame. With the illustrative 50 ms limit, the cabin stream has no usable frame for the clutch event.

![Two frames match the brake event. Only the driver stream matches the clutch event.](../assets/sync.gif)

**Try it.** Append 2008 to the cabin timestamps. The clutch event at 1995 ms will match a frame 13 ms later. These numbers illustrate the algorithm and do not measure hardware accuracy.
