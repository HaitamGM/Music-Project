import pandas as pd
import random
import os

# --- CONFIG ---
# We use absolute paths to avoid "File Not Found" errors
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
KAGGLE_FILE = os.path.join(BASE_DIR, 'data', 'dataset.csv')
OUTPUT_FILE = os.path.join(BASE_DIR, 'data', 'user_history.csv')
USERS = ['Ahmed', 'Sarah', 'TeamJur', 'Guest', 'Professor']

def generate_user_data():
    if not os.path.exists(KAGGLE_FILE):
        print(f"❌ Error: Please put the Kaggle file at: {KAGGLE_FILE}")
        return

    print("Loading Kaggle Dataset...")
    df_songs = pd.read_csv(KAGGLE_FILE)
    
    # Clean Data
    df_songs = df_songs.dropna(subset=['track_name', 'track_genre', 'duration_ms'])
    
    history_data = []
    print("Assigning songs to users...")
    
    for _ in range(2000): # Create 2000 listening events
        user = random.choice(USERS)
        song = df_songs.sample(1).iloc[0]
        
        history_data.append({
            'user': user,
            'track_name': song['track_name'],
            'artists': song['artists'],
            'genre': song['track_genre'],
            'listening_time_min': round(song['duration_ms'] / 60000, 2) 
        })
        
    df_history = pd.DataFrame(history_data)
    df_history.to_csv(OUTPUT_FILE, index=False)
    print(f"✅ Success! Created '{OUTPUT_FILE}'.")

if __name__ == "__main__":
    generate_user_data()