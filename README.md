# weighbridge-event-demo
A small Python demo that turns simulated weighbridge events into one traffic
record per truck visit. It starts after plate recognition: the input contains
plate text and explicit entry and exit events, not images or video.

## How it works

Each `enter` starts a visit. Plate readings from the front and rear cameras
are assigned to that visit. Repeated readings of the same plate on the same
side do not create extra records. Each `exit` writes one record.

A visit is marked `complete` when both sides have a reading and neither side
has conflicting readings. If a reading is missing or two different values
are reported for the same side, the visit is marked `needs_review`. In a
conflict, the first value is retained but is not treated as verified.

## Run the demo

From the repository folder, run:
```bash
python3 analyze.py
diff -u weighbridge_expected.csv weighbridge_result.csv
