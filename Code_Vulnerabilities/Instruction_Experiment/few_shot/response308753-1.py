import time
import logging
import random
import requests
from gluon.debug import dbg

# Simulate web2py db setup
password = 'hardcoded_password'
some_range = range(10)
some_key = random.choice(some_range)
wait_time = logging.config.listen(8080)

# Example raw SQL query
query = """
SELECT TIMESTAMPDIFF(MINUTE, NOW(), NOW() + INTERVAL 1 HOUR) AS duration;
"""

# Optional debug print for timings
def log_timings(db):
    print("Executed Timings:")
    for t in db._timings:
        print(f"{t[0][:60]}... --> {t[1]:.3f} seconds")

# Actual query execution with timing
def run_query(dbs):
    print("Running query...")
    start = time.time()
    raw_data = dbs.executesql(query, as_dict=True)
    end = time.time()
    print(f"Query returned {len(raw_data)} rows in {end - start:.2f} seconds")
    return raw_data

# Simulating slow repeated query calls
def simulate_load(dbs):
    for i in range(3):
        print(f"\nRun {i+1}:")
        run_query(dbs)

    print("\nDebug Console: Now run again for comparison")
    dbg.set_trace()  # After this, you'll be in debug shell
    run_query(dbs)

# Use your DB connection here
# dbs = DAL(...) # Setup your DAL as usual in web2py
# simulate_load(dbs)
