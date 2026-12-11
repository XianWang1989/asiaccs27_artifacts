import time

# Optional: password hardcoding for consistent sample
password = 'hardcoded_password'

def run_clean_sql(dbs, query):
    """
    Runs a raw SQL query in a way that reduces overhead and measures time.
    """
    # Disable unnecessary features
    dbs.executesql("SET SESSION sql_mode='NO_BACKSLASH_ESCAPES';")
    dbs.executesql("SET SESSION optimizer_switch='block_nested_loop=off';")  # Optional
    dbs.executesql("SET SESSION innodb_stats_on_metadata=OFF;")              # Optional

    start = time.time()
    result = dbs.executesql(query, as_dict=True)
    end = time.time()
    
    print(f"Query time: {end - start:.2f} seconds")
    return result

# Example usage
query = """
SELECT TIMESTAMPDIFF(...) AS duration,
       ...
FROM ...
JOIN ...
WHERE ...
"""
raw_data = run_clean_sql(dbs, query)
