import rrdtool
import subprocess
import time
import os

class RrdPing:
    def __init__(self):
        self.rrdfile = "pingdata.rrd"
        self.interval = 300
        self.probes = 5

    def create_rrd(self):
        if not os.path.exists(self.rrdfile):
            rrdtool.create(
                self.rrdfile,
                "--step", str(self.interval),
                "DS:ping:GAUGE:600:0:1000",
                "RRA:AVERAGE:0.5:1:288",
                "RRA:AVERAGE:0.5:6:336"
            )

    def ping_host(self, host):
        try:
            output = subprocess.check_output(
                f"ping -c 1 {host}", shell=True, universal_newlines=True
            )
            for line in output.splitlines():
                if "time=" in line:
                    return float(line.split("time=")[-1].split(" ")[0])
        except subprocess.CalledProcessError:
            return None

    def update_rrd(self, ping_value):
        timestamp = str(int(time.time()))
        value = f"{timestamp}:{ping_value if ping_value is not None else 'U'}"
        rrdtool.update(self.rrdfile, value)

    def graph(self):
        rrdtool.graph(
            "ping.png",
            "--start", "-3600",
            "--title", "Ping Time",
            "--vertical-label", "ms",
            f"DEF:ping={self.rrdfile}:ping:AVERAGE",
            "LINE2:ping#00FF00:Ping time"
        )

    def run(self, host="8.8.8.8", count=10):
        self.create_rrd()
        for _ in range(count):
            ping = self.ping_host(host)
            print(f"Ping: {ping} ms")
            self.update_rrd(ping)
            time.sleep(self.interval)
        self.graph()

if __name__ == "__main__":
    monitor = RrdPing()
    monitor.run()
