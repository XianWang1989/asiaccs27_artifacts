def test_sql():
    import time
    query = 'SELECT ...'  # Use full query here
    start = time.time()
    rows = db.executesql(query, as_dict=True)
    elapsed = time.time() - start
    return dict(duration=elapsed, rows=len(rows))
