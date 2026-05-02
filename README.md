# Disclaimer

This project was built for educational purposes to understand how port scanning and socket programming work. It is not intended to be used against hosts you do not own or have explicit written permission to test. Unauthorized port scanning may violate local laws and the terms of service of your network provider. The author takes no responsibility for any misuse of this tool.

Only run it against your own machines or in a controlled lab environment.

## Port_scanner

A small GUI tool that scans ports 1–1024 on a given host and shows which ones are open alongside the service name. Built with customtkinter, runs 100 threads concurrently so the scan finishes in a few seconds.

### Setup

pip install customtkinter
python Port_scanner.py

### Usage

Enter a hostname or IP address in the input field and hit Scan. The progress bar tracks completion across all 1024 ports. Results appear in a scrollable table showing the port number and the detected service name (falls back to "unknown" if the system can't identify it).

### Notes

Scans ports 1 to 1024 only — well-known ports range. Uses a 1.5 second timeout per port. With 100 workers that still means the worst case is roughly 15 seconds if everything times out, so scanning an unresponsive host will take a while.

Only tests TCP connectivity (SOCK_STREAM). UDP ports are not scanned.


### Requirements

Python 3.8+
customtkinter — https://github.com/TomSchimansky/CustomTkinter
