import pandas as pd

# Read the original file
games = pd.read_csv("video_games_raw.csv")

print("VIDEO GAME CATALOG MANAGER")

# Ask the user for a row number
row = int(input("Enter a row number to inspect: "))

# Select the game using iloc
selected_game = games.iloc[row]

# Display the selected game
print("\nSelected Game:")
print("Title:", selected_game["Title"])
print("Platform:", selected_game["Platform"])
print("Genre:", selected_game["Genre"])
print("Rating:", selected_game["Rating"])
print("Current Status:", selected_game["Status"])

# Ask the user for a new status
new_status = input("Enter a new status: ")

# Update the status using at
games.at[row, "Status"] = new_status

# Add the Recommended column
games["Recommended"] = "No"

# Update recommended games using loc
games.loc[(games["Rating"] >= 8) & (games["Price"] <= 40), "Recommended"] = "Yes"

# Filter recommended games using query
recommended_games = games.query("Recommended == 'Yes'")

# Display recommended games
print("\nRecommended Games:")
print(recommended_games[["Title", "Platform", "Price", "Rating"]])

# Save the updated catalog
games.to_csv("video_games_cleaned.csv", index=False)

print("\nThe catalog has been updated.")
print("Saved as video_games_cleaned.csv.")