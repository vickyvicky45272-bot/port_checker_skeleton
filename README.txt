VirtualWorks Cyber Security Internship
Task 2: Port Status Checker — Completed

OBJECTIVE
Build a small Python TCP port status checker for authorized practice targets.

FILES
- port_checker_skeleton.py: completed Python program
- permission_and_ethics.md: safe-use and permission note
- port_reference.md: common TCP port reference
- test_plan.md: test procedure and results

HOW IT WORKS
The program accepts one TCP port or an inclusive port range. It validates that
ports are between 1 and 65535, rejects backwards ranges, and limits each check
to 100 ports. It resolves the host name, then uses a TCP socket and connect_ex()
with a 1-second timeout. A return value of 0 is reported as Open; other results
are reported as Closed. The socket is closed after each attempt.

AUTHORIZED USE
Use only on your own computer (127.0.0.1) or the Nmap practice host
(scanme.nmap.org), and only within the light-use limits stated by Nmap.
Permission is required before testing any other system. Do not use this tool
to access or disrupt systems.

HOW TO RUN
1. Install Python 3.
2. Open a terminal in this folder.
3. Run: python port_checker_skeleton.py
4. Enter an allowed host and a port or range, for example 127.0.0.1 and 8000.

TEST RESULTS
The following input-validation tests were run against the completed program:
- Port 8000: accepted as [8000].
- Range 7995-8005: accepted as 11 ports.
- Input abc: rejected with a clear invalid-input message.
- Port 0 and 70000: rejected because valid ports are 1-65535.
- Range 1-500: rejected because it exceeds the 100-port limit.
- Range 25-20: rejected because the start is greater than the end.
- Unapproved host: rejected before any connection attempt.

LOCAL CONNECTION TEST
To verify Open/Closed behavior on your own device, start a local server in a
second terminal with: python -m http.server 8000
Then run the checker for host 127.0.0.1 and port 8000 (expected Open).
Stop the server with Ctrl+C and run the same check again (expected Closed).
Actual device/network output can differ; record your own output here.

PORT NOTES
- 22 (SSH): encrypted remote login.
- 80 (HTTP): web traffic without TLS encryption.
- 443 (HTTPS): web traffic protected by TLS encryption.

LIMITATIONS
This is a basic TCP connection checker. A timeout or blocked connection can
also appear as Closed; it does not reliably distinguish a firewall-filtered
port from a closed port.
