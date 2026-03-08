import pandas as pd

def matches_to_dataframe(matches):

    rows = []

    for match in matches:
        rows.append({
            "date": match["utcDate"][:10],
            "matchday": match["matchday"],
            "home_team": match["homeTeam"]["shortName"],
            "away_team": match["awayTeam"]["shortName"],
            "home_goals": match["score"]["fullTime"]["home"],
            "away_goals": match["score"]["fullTime"]["away"],
            "winner": match["score"]["winner"]
        })

    return pd.DataFrame(rows)