from flask import Blueprint, render_template, request
from .data_manager import load_data

main = Blueprint('main', __name__)

# --- PAGE 1 ---
@main.route('/')
def dashboard():
    df_history, _ = load_data()
    top_genres = df_history.groupby('genre')['listening_time_min'].sum().sort_values(ascending=False).head(8)
    return render_template('page1_dashboard.html', labels=top_genres.index.tolist(), values=top_genres.values.tolist())

# --- PAGE 2 ---
@main.route('/recommendations', methods=['GET', 'POST'])
def recommendations():
    df_history, df_songs = load_data()
    users = df_history['user'].unique()
    recs = []
    selected_user = None
    fav_genre = None

    if request.method == 'POST':
        selected_user = request.form.get('user')
        user_history = df_history[df_history['user'] == selected_user]
        
        if not user_history.empty:
            fav_genre = user_history.groupby('genre')['listening_time_min'].sum().idxmax()
            genre_songs = df_songs[df_songs['track_genre'] == fav_genre]
            recs = genre_songs.sort_values(by='popularity', ascending=False).head(6).to_dict(orient='records')

    return render_template('page2_recs.html', users=users, recs=recs, user=selected_user, genre=fav_genre)

# --- PAGE 3 ---
@main.route('/stats', methods=['GET', 'POST'])
def user_stats():
    df_history, _ = load_data()
    users = df_history['user'].unique()
    user_top_tracks = []
    selected_user = None

    if request.method == 'POST':
        selected_user = request.form.get('user')
        user_data = df_history[df_history['user'] == selected_user]
        top_tracks = user_data['track_name'].value_counts().head(5)
        
        for track, count in top_tracks.items():
            artist = user_data[user_data['track_name'] == track]['artists'].iloc[0]
            user_top_tracks.append({'name': track, 'artist': artist, 'count': count})

    return render_template('page3_user_stats.html', users=users, stats=user_top_tracks, user=selected_user)