import pandas as pd
import os
import pytz
def run_clickstream_transform():
    print("Running clickstream transform...")

os.makedirs("../data/processed", exist_ok=True)
input_csv = "../data/raw/clickstream.csv"
output_csv = "../data/processed/clickstream_clean.csv"

chunksize = 50000
cleaned_chunks = []
all_unique_locations = set()

# csv rows iteration
for chunk in pd.read_csv(input_csv, chunksize=chunksize):
    chunk.columns = chunk.columns.str.lower().str.strip()

    if "location" in chunk.columns:
        all_unique_locations.update(chunk["location"].dropna().unique())

    cleaned_chunks.append(chunk)

print("Unique locations found:", all_unique_locations)

# created timezone map from location column
tz_map = {
    loc: (pytz.country_timezones.get(loc)[0] if pytz.country_timezones.get(loc) else "UTC")
    for loc in all_unique_locations
}

print("Generated tz_map:\n", tz_map)

# second loop for utc conversion and cleaning
final_chunks = []

for chunk in cleaned_chunks:
    # Check for necessary columns
    if {"click_time", "location"}.issubset(chunk.columns):
        # change clicktime column values from string to datetime
        chunk["click_time"] = pd.to_datetime(
            chunk["click_time"], errors="coerce", dayfirst=True
        )
        # remove duplicates
        chunk.drop_duplicates(inplace=True)

        # utc conversion
        for loc, group_idx in chunk.groupby("location").groups.items():
            tz = tz_map.get(loc, "UTC")
            chunk.loc[group_idx, "click_time"] = (
                chunk.loc[group_idx, "click_time"]
                    .dt.tz_localize(None)
                    .dt.tz_localize(
                        tz,
                        nonexistent="shift_forward",
                        ambiguous="NaT"
                    )
                    .dt.tz_convert("UTC")
            )

    final_chunks.append(chunk)

# Save output to CSV
final_df = pd.concat(final_chunks, ignore_index=True)
final_df.to_csv(output_csv, index=False)

print("Clickstream cleaned and saved!")
print("Clickstream records after cleaning:", len(final_df))


if __name__ == "__main__":
    run_clickstream_transform()
