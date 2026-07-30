import pandas as pd
df = pd.read_excel("sample_-_superstore.xls")
df = df.drop_duplicates()
df.to_excel("cleaned_data.xlsx", index=False)
print("Data cleaned successfully!")