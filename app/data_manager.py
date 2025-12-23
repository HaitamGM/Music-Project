import pandas as pd
import os

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DATA_DIR = os.path.join(BASE_DIR, 'data')

def load_data():
    songs_path = os.path.join(DATA_DIR, 'dataset.csv')
    history_path = os.path.join(DATA_DIR, 'user_history.csv')

    if not os.path.exists(songs_path):
        raise FileNotFoundError(f"❌ Missing 'dataset.csv' in {DATA_DIR}")
    
    if not os.path.exists(history_path):
        raise FileNotFoundError("❌ Missing 'user_history.csv'. Run setup_data.py first!")

    df_songs = pd.read_csv(songs_path)
    df_history = pd.read_csv(history_path)

    return df_history, df_songs