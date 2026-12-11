import time

# Raw SQL query (simplified placeholder)
query = """
SELECT TIMESTAMPDIFF(...) AS duration,
       TIMESTAMPDIFF(...) - INTERVAL 1 HOUR,
       TIMESTAMP(...) + INTERVAL CAST(...) AS timediff,
       ris.ODATE as date,
       CONCAT(...) as service
FROM ... AS ris
JOIN ... as sd ON ris.... = sd....
WHERE ris.... != '0000-00-00 00:00:00'
  AND ris.... != '0000-00-00 00:00:00'
  AND ris.... >= '2010-08-15'
  AND ris.... <= '2014-08-22'
"""

# Measure time before and after executesql
start_time = time.time()
raw_data = db.executesql(query, as_dict=True)
end_time = time.time()

print(f"Query returned {len(raw_data)} rows in {end_time - start_time:.2f} seconds")
