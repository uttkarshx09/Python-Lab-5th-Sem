import pandas as pd

url = "https://www.w3schools.com/html/html_tables.asp"
df = pd.read_html(url)

print("Number of tables found:", len(df))
print(df[0])
