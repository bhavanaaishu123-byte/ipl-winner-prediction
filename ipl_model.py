import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score

# Load dataset
df = pd.read_csv("matches.csv")

# Fix season
df['season'] = df['season'].str[:4]
df['season'] = df['season'].astype(int)

# Keep last 5 years
df = df[df['season'] >= 2019]
df = df[df['winner'].notna()]

# Select columns
df = df[['team1', 'team2', 'toss_winner', 'toss_decision', 'winner']]
# Encode
le_team = LabelEncoder()
le_decision = LabelEncoder()

df['team1'] = le_team.fit_transform(df['team1'])
df['team2'] = le_team.transform(df['team2'])
df['toss_winner'] = le_team.transform(df['toss_winner'])
df['winner'] = le_team.transform(df['winner'])
df['toss_decision'] = le_decision.fit_transform(df['toss_decision'])

# Split
X = df[['team1', 'team2', 'toss_winner', 'toss_decision']]
y = df['winner']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Accuracy
y_pred = model.predict(X_test)
print("Model Accuracy:", accuracy_score(y_test, y_pred))

# -------- MANUAL PREDICTION --------

print("\nAvailable Teams:")
print(le_team.classes_)

team1 = input("\nEnter Team 1 exactly as above: ")
team2 = input("Enter Team 2 exactly as above: ")
toss_winner = input("Enter Toss Winner: ")
toss_decision = input("Enter Toss Decision (bat/field): ")

# Encode input
team1_enc = le_team.transform([team1])[0]
team2_enc = le_team.transform([team2])[0]
toss_winner_enc = le_team.transform([toss_winner])[0]
toss_decision_enc = le_decision.transform([toss_decision])[0]

prediction = model.predict([[team1_enc, team2_enc, toss_winner_enc, toss_decision_enc]])

print("\nPredicted Winner:", le_team.inverse_transform(prediction)[0])