col_name = df_raw.columns[10]
df_raw['type'] = df_raw[col_name].map(type)
print(df_raw[df_raw['type'] != str][[col_name, 'type']])
