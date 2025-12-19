from datetime import datetime
ioc_file = "iocs.txt"
log_file = "logs.log"
alert_file = "ioc_alerts.log"


iocs = []

with open(ioc_file, "r") as file:
    for line in file:
        clean_line = line.strip()
        iocs.append(clean_line)


with open(log_file, "r") as file:

    for line in file:
        for ioc in iocs:
            alerts = open(alert_file, "a")
            if ioc in line:
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                alerts.write(
                    
                    f"[{timestamp}] ALERT: IOC {ioc} found in log line: {line.strip()}\n"
                )
                alerts.close()