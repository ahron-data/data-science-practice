import pandas as pd
df=pd.read_csv("titles.csv")
print(df.head())
print("/n컬럼목록")
print(df.columns)
print("/nrelease_year 평균")
print(df["release_year"].mean())
print(df["imdb_score"].mean())
print(df["type"].value_counts())
