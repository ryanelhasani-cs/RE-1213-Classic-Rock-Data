"""Load the song data and add a decade column"""
from pathlib import Path
import pandas as pd

CSV_PATH = Path(__file__).parent / "UltimateClassicRock.csv"
FEATURES = ["Danceability", "Energy", "Loudness", "Speechiness", "Acousticness", "Instrumentalness", "Liveness", "Valence", "Tempo"]

def load_songs():
    songs = pd.read_csv(CSV_PATH)
    songs["Decade"] = songs["Year"] // 10 * 10
    return songs
