import pandas as pd 
from src.sql_connection import create_connection

# CSV read 
df = pd.read_csv("data/Hr_Analytics_Cleaned.csv")

# Mysql Connection 
conn = create_connection()
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS employee ")

columns =[]

for col in df.columns:

    if df[col].dtype =="int64":
        datatype = "INT"
    elif df[col].dtype == "float64":
        datatype ="FLOAT"
    else:
        datatype = "VARCHAR(255)"

    columns.append(f"`{col}` {datatype}")

create_table =f"""
CREATE TABLE employee(
{",".join(columns)}
)
"""

cursor.execute(create_table)

print("Table created Successfully ")

# Insert Query 
cols = ", ".join([f"`{i}`" for i in df.columns])

placeholders = ",".join(["%s"] * len(df.columns))

query =f"""
INSERT INTO employee ({cols})
VALUES ({placeholders})
"""

# Data import 
for row in df.itertuples(index=False,name=None):
    cursor.execute(query,row)

conn.commit()

print("DATA IMPORTED SUCCESSFULLY ")

cursor.close()
conn.close()