import os

import pyogrio
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = os.environ["BASE_DIR"]
OUT_DIR = os.path.join(os.path.dirname(__file__), "fixtures", "fgbs")
YEARS = ["25", "26"]

os.makedirs(OUT_DIR, exist_ok=True)

for year in YEARS:
    df = pyogrio.read_dataframe(
        os.path.join(BASE_DIR, "fgbs", f"pluto{year}.fgb"),
        where="(borough = 'MN' AND block = 850) OR (borough = 'QN' AND block = 21 AND lot = 1)",
    )
    out_path = os.path.join(OUT_DIR, f"pluto{year}.fgb")
    if os.path.exists(out_path):
        os.remove(out_path)
    pyogrio.write_dataframe(df, out_path, driver="FlatGeobuf", SPATIAL_INDEX="YES")
    print(f"Wrote {len(df)} parcels to {out_path}")
