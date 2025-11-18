import pandas as pd

def main():
    data = {
        "Team": ["A", "A", "B", "B", "B", "C"],
        "Player": ["Alice", "Bob", "Charlie", "David", "Eve", "Frank"],
        "Points": [10, 15, 8, 20, 12, 7],
        "Assists": [5, 7, 2, 6, 3, 1]
    }

    df = pd.DataFrame(data)
    print("Original DataFrame:\n")
    print(df)
    print("-" * 50)

    grouped_sum = df.groupby("Team").sum(numeric_only=True)
    print("\nSum per Team:")
    print(grouped_sum)
    print("-" * 50)

    grouped_mean = df.groupby("Team").mean(numeric_only=True)
    print("\nMean per Team:")
    print(grouped_mean)
    print("-" * 50)

    agg_example = df.groupby("Team").agg({
        "Points": "mean",
        "Assists": "sum"
    })
    print("\nCustom Aggregation (mean of points, sum of assists):")
    print(agg_example)
    print("-" * 50)

    players_per_team = df.groupby("Team")["Player"].count().reset_index(name="NumPlayers")
    print("\nNumber of players per team:")
    print(players_per_team)
    print("-" * 50)

    print("\nIterate over each team:")
    for team, group in df.groupby("Team"):
        print(f"\nTeam {team}:\n", group)
    print("-" * 50)

    strong_teams = df.groupby("Team").filter(lambda g: g["Points"].sum() >= 25)
    print("\nTeams with total points >= 25:")
    print(strong_teams)
    print("-" * 50)

    df["Points_normalized"] = df.groupby("Team")["Points"].transform(lambda x: x - x.mean())
    print("\nDataFrame with Points normalized within each team:")
    print(df)


if __name__ == "__main__":
    main()
