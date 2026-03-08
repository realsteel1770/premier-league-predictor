from src.Fetch_matches import fetch_pl_matches
from src.process_matches import matches_to_dataframe

def update_dataset():

    matches = fetch_pl_matches(season=2024)

    df = matches_to_dataframe(matches)

    df.to_csv("data/pl_matches.csv", index=False)

    print("Dataset updated")

if __name__ == "__main__":
    update_dataset()