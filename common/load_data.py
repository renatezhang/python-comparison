"""Shared data loading for the visualization comparison notebooks.

Every notebook loads the astronaut data through this module, so all five
library versions work with exactly the same cleaned dataset.

Data file: Kaggle, mexwell/astronauts-in-space-missions (version 1),
a copy of the CORGIS Astronauts dataset.
Original source: Stavnichuk, M. & Corlett, T. (2020). Astronaut database.
Mendeley Data, V1. https://doi.org/10.17632/86tsnnbv2w.1
"""

from pathlib import Path

import pandas as pd

# Path to the CSV, relative to this file: <project>/data/astronauts.csv
DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "astronauts.csv"

# Original column names -> short names used in all notebooks.
# Short names without dots or spaces avoid problems in Altair, where a dot
# in a column name is read as access to a nested field.
COLUMN_NAMES = {
    "Profile.Astronaut Numbers.Overall": "number_overall",
    "Profile.Astronaut Numbers.Nationwide": "number_nationwide",
    "Profile.Name": "name",
    "Profile.Gender": "sex",
    "Profile.Birth Year": "year_of_birth",
    "Profile.Nationality": "nationality",
    "Profile.Military": "military",
    "Profile.Selection.Group": "selection_group",
    "Profile.Selection.Year": "selection_year",
    "Profile.Lifetime Statistics.Mission count": "total_missions",
    "Mission.Role": "occupation",
    "Mission.Year": "year_of_mission",
    "Mission.Name": "mission_title",
    "Mission.Vechicles.Ascent": "ascent_vehicle",
    "Mission.Vechicles.Orbit": "orbit_vehicle",
    "Mission.Vechicles.Decent": "descent_vehicle",
    "Mission.Durations.Mission duration": "hours_mission",
    "Profile.Lifetime Statistics.Mission duration": "total_hours",
    "Mission.Durations.EVA duration": "eva_hours_mission",
    "Profile.Lifetime Statistics.EVA duration": "total_eva_hours",
}

# Spelling variants in the original data that describe the same occupation.
OCCUPATION_FIXES = {
    "other (space tourist)": "space tourist",
    "spaceflight participant": "space tourist",
    "other (journalist)": "journalist",
    "msp": "mission specialist",  # mission specialist
    "psp": "payload specialist",  # payload specialist
}


def load_astronauts(path=DATA_PATH):
    """Load the astronaut dataset and return a cleaned DataFrame.

    Each row is one astronaut on one mission.
    """
    df = pd.read_csv(path)

    # Stop with a clear message if the file has unexpected columns
    missing = [col for col in COLUMN_NAMES if col not in df.columns]
    if missing:
        raise ValueError(f"Missing columns in {path}: {missing}")

    df = df.rename(columns=COLUMN_NAMES)

    # Military status: True/False -> readable labels for legends
    df["military_civilian"] = (
        df["military"].astype(str).str.lower().map({"true": "military", "false": "civilian"})
    )

    # Harmonise occupation labels ("Pilot" / "pilot", tourist variants)
    df["occupation"] = df["occupation"].str.strip().str.lower().replace(OCCUPATION_FIXES)

    # Group nationalities: the USA and USSR/Russia account for most missions,
    # and around 40 other countries would make charts unreadable
    df["nationality_group"] = df["nationality"].where(
        df["nationality"].isin(["U.S.", "U.S.S.R/Russia"]), "Other"
    )

    # Derived variables used in the visualizations
    df["age_at_mission"] = df["year_of_mission"] - df["year_of_birth"]
    df["mission_days"] = df["hours_mission"] / 24

    # Categorical types keep a consistent order in legends and axes
    for col in ["sex", "military_civilian", "nationality_group", "occupation"]:
        df[col] = df[col].astype("category")

    return df


if __name__ == "__main__":
    # Quick check: run "python common/load_data.py" from the project folder
    data = load_astronauts()
    print(data.shape)
    print(data.head())