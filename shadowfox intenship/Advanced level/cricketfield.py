import pandas as pd

# STEP 1: CREATE DATASET
data = [
    [1, 1, "India", "Virat Kohli", "1.2", "Cover", "Stops ball cleanly", "CP", "", 1, 1, "Mumbai"],
    [1, 1, "India", "Virat Kohli", "2.3", "Cover", "Direct hit runout", "GT", "RO", 0, 2, "Mumbai"],
    [1, 1, "India", "Hardik Pandya", "3.1", "Midwicket", "Missed catch", "DC", "", -2, 3, "Mumbai"],
    [1, 1, "India", "Hardik Pandya", "4.4", "Midwicket", "Good fielding", "CP", "", 1, 4, "Mumbai"],
    [1, 1, "India", "Glenn Maxwell", "5.2", "Point", "Catch taken", "C", "", 0, 5, "Mumbai"],
    [1, 1, "India", "Glenn Maxwell", "6.1", "Point", "Missed runout chance", "", "MRO", -1, 6, "Mumbai"],
    [1, 1, "India", "Glenn Maxwell", "7.3", "Point", "Direct hit", "", "DH", 0, 7, "Mumbai"]
]

columns = ["Match No", "Innings", "Team", "Player", "Ballcount",
           "Position", "Description", "Pick", "Throw",
           "Runs", "Overcount", "Venue"]

df = pd.DataFrame(data, columns=columns)

print("📊 DATASET:\n")
print(df)

# STEP 2: DEFINE WEIGHTS
weights = {
    "CP": 2, # Clean Pick
    "GT": 3, # Good Throw
    "C": 5, # Catch
    "DC": -5, # Drop Catch
    "ST": 6, # Stumping
    "RO": 6, # Run Out
    "MRO": -3, # Missed Run Out
    "DH": 4 # Direct Hit
}


# STEP 3: CALCULATE SCORE
def calculate_score(row):
    score = 0

    # Pick contribution
    if row["Pick"] in weights:
        score += weights[row["Pick"]]

    # Throw contribution
    if row["Throw"] in weights:
        score += weights[row["Throw"]]

    # Runs saved/conceded
    score += row["Runs"]

    return score

df["Score"] = df.apply(calculate_score, axis=1)

# STEP 4: PERFORMANCE SCORE (PS)
performance = df.groupby("Player")["Score"].sum().reset_index()

print("\n🏏 PERFORMANCE SCORE:\n")
print(performance)


# STEP 5: SAVE FILES (SUBMISSION)

df.to_excel("fielding_dataset.xlsx", index=False)
performance.to_excel("performance_score.xlsx", index=False)

print("\nFiles saved: fielding_dataset.xlsx & performance_score.xlsx")
