import sqlite3
from pathlib import Path
import pandas as pd

base_dir = Path(__file__).resolve().parent.parent
data_dir = base_dir / "data"
db_path = data_dir / "hospital_ops.db"

files = {
    "HDHI Admission data.csv": "admissions",
    "HDHI Mortality Data.csv": "mortality",
    "HDHI Pollution Data.csv": "pollution",
    "table_headings.csv": "table_headings",
}

conn = sqlite3.connect(db_path)

for csv_name, table in files.items():
    path = data_dir / csv_name
    if not path.exists():
        print(f"Missing file: {csv_name}")
        continue

    df = pd.read_csv(path, low_memory=False)
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_", regex=False)
        .str.replace(".", "", regex=False)
        .str.replace("/", "_", regex=False)
        .str.replace("-", "_", regex=False)
    )
    df.to_sql(table, conn, if_exists="replace", index=False)
    print(f"Loaded {table}: {df.shape[0]} rows")

conn.close()
