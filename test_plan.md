# Test plan and results

Validation checks:
1. Enter 8000 — accepted as a single port.
2. Enter 7995-8005 — accepted as 11 ports.
3. Enter abc — rejected as invalid input.
4. Enter 0 or 70000 — rejected; ports must be 1-65535.
5. Enter 1-500 — rejected; more than 100 ports.
6. Enter 25-20 — rejected; backwards ranges are not accepted.
7. Enter an unapproved host — rejected before connecting.

Local Open/Closed check (run on your own device):
1. Start `python -m http.server 8000` in a second terminal.
2. Check 127.0.0.1 port 8000; expected result: Open.
3. Stop the server with Ctrl+C.
4. Check again; expected result: Closed.

Do not claim the local connection test passed until you run it on your device.
The README explains how to record your actual output.
