import os
import pandas as pd

# 1. File paths set karein
raw_path = os.path.join("data_raw", "raw_telemetry.csv")
clean_path = os.path.join("data_clean", "cleaned_telemetry.csv")
os.makedirs("data_clean", exist_ok=True)

# 2. Raw data load karein
df = pd.read_csv(raw_path)
print("Initial rows:", len(df))

# 3. Exact duplicate rows hatayein
df = df.drop_duplicates()

# 4. Text columns clean karein (spaces hatana aur standard casing)
df["meter_id"] = df["meter_id"].astype(str).str.strip().str.upper()
df["comm_status"] = df["comm_status"].astype(str).str.strip().str.title()
# 'Ok' ko 'OK' mein standardize karein
df["comm_status"] = df["comm_status"].replace({"Ok": "OK", "Non-Comm": "Non-Comm"})

# 5. Dates ko ek standard format (YYYY-MM-DD) mein convert karein
df["reading_date"] = pd.to_datetime(df["reading_date"], format="mixed", errors="coerce").dt.strftime("%Y-%m-%d")

# 6. Numeric columns convert karein aur invalid values handle karein
df["kwh_consumed"] = pd.to_numeric(df["kwh_consumed"], errors="coerce")
df["voltage_v"] = pd.to_numeric(df["voltage_v"], errors="coerce")

# Negative kWh ko 0 (ya flag) mein badlein—kyunki consumption negative nahi hona chahiye
df["kwh_flag_negative"] = df["kwh_consumed"] < 0
df.loc[df["kwh_consumed"] < 0, "kwh_consumed"] = 0.0

# Non-Comm logs mein missing kWh ko 0.0 bhar dein
df.loc[(df["comm_status"] == "Non-Comm") & (df["kwh_consumed"].isna()), "kwh_consumed"] = 0.0

# Invalid hours (0 se 23 ke bahar) ko flag/filter karein
df["valid_hour"] = df["hour_of_day"].between(0, 23)

# Missing voltage ko median voltage se fill karein
median_voltage = df["voltage_v"].median()
df["voltage_v"] = df["voltage_v"].fillna(median_voltage).round(1)

# 7. Cleaned dataset save karein
df.to_csv(clean_path, index=False)
print("Cleaned rows:", len(df))
print("\n--- Cleaned Preview ---")
print(df.to_string(index=False))