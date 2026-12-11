import rrdtool
import time
import os
import subprocess

class RrdPing:
    def __init__(self):
        self.rrdfile = 'pingstats.rrd'
        self.interval = 300  # 5 minutes
        self.probes = 5
        self.target_host = '8.8.8.8'  # Google DNS for testing

    def create_rrd(self):
        if not os.path.exists(self.rrdfile):
            print("Creating RRD...")
            rrdtool.create(
                self.rrdfile,
                '--step', str(self.interval),
                'DS:latency:GAUGE:600:0:1000',
                'RRA:AVERAGE:0.5:1:288'
            )

    def ping_and_update(self):
        print(f"Pinging {self.target_host}...")
        try:
            result = subprocess.check_output(
                f"ping -c 1 {self.target_host} | grep time=",
                shell=True
            ).decode()
            latency = float(result.split('time=')[1].split(' ')[0])
        except Exception:
            latency = 0  # Failed ping

        print(f"Latency: {latency} ms")
        rrdtool.update(self.rrdfile, f'N:{latency}')

    def graph(self):
        print("Generating graph...")
        rrdtool.graph(
            'ping_graph.png',
            '--start', '-1h',
            '--end', 'now',
            '--vertical-label=Latency (ms)',
            f'DEF:latency={self.rrdfile}:latency:AVERAGE',
            'LINE2:latency#FF0000:Ping Latency'
        )

if __name__ == '__main__':
    ping = RrdPing()
    ping.create_rrd()
    
    for _ in range(12):  # simulate 1 hour of pings (12 x 5min)
        ping.ping_and_update()
        time.sleep(1)  # for demo, using 1 second instead of 5 minutes

    ping.graph()
