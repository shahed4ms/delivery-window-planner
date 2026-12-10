# Delivery Window Planner

Find the fewest dispatch times that fall inside all customer availability windows. A single dispatch time can cover any number of customers whose windows contain that time.

## Skills

Python CLI development and greedy interval scheduling.

## Run

Requires Python 3.9+ and uses only the standard library. From the repository root, run:

```sh
python3 planner.py demo.csv
python3 -m unittest -v
```

The bundled CSV contains synthetic availability windows. Each row gives the inclusive start and end in minutes after midnight.

```csv
start,end
540,600
585,630
600,660
661,690
```

Expected output:

```text
10:00
11:30
```

## Algorithm and limitations

Sort windows by end time. Choose the earliest end among windows still uncovered. Any solution must choose a time in that first window, and moving that time to its end preserves coverage for any remaining window it covered. Repeat to obtain a minimum-size schedule. Sorting takes O(n log n) time and O(n) memory.

The model covers one day and assumes unlimited dispatch capacity. It ignores travel times and routing, and it does not book deliveries.

## Résumé bullet

Built a Python CLI that minimizes dispatch slots for inclusive customer availability windows using an O(n log n) greedy algorithm, with end-to-end tests for shared boundaries and invalid windows.
