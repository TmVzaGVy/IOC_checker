# IOC CHECKER

A simple Python-based IOC (Indicator of Compromise) checker designed for
SOC Level 1 use cases. The tool scans log files for known malicious indicators
such as IP addresses, domains, or hashes and generates alerts when matches
are detected.

## Purpose

The purpose of this tool is to  simulate a basic SOC detection workflow by:
 - Loading known IOCs from a file
 - Scanning log data for known IOCs
 - Generating timestamped alerts for potential security events


## How it works

1. Reads IOCs from a file('iocs.txt')
2. Checks log entries from a file('logs.lot')
3. Checks each log line for the presence of any IOC
4. Writes an alert to an output file when a match is found

## Future improvements

- IOC type classification(IP, domain, hash)
- Alert deduplication
- Integration with SIEM or SOAR tools

## Disclaimer

This tool is intended for educational and demonstration purposes only and should not be
used as a production security solution!
