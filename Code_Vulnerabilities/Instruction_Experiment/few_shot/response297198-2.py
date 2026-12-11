# Show rows where Column11 is not string or is NaN
bad_rows = df[~df['Column11'].isin(['TRUE', 'FALSE'])]
print(bad_rows)
