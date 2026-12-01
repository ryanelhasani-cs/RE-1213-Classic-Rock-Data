"""Compare a song with decade averages using scaled Euclidean distance."""
from data import FEATURES # The categories I already wrote in the data file


def compare_song_decades(songs, song):
    # Finds the mean and stdv for each of the categories for all songs, then compares it to the decade by distance
    # Features with no variation or too little data cannot be standardized.
    means = songs[FEATURES].mean()
    stdv = songs[FEATURES].std()

    standardized = (songs[FEATURES] - means) / stdv
    decade_averages = standardized.groupby(songs["Decade"]).mean()

    selected = (song[FEATURES].astype(float) - means) / stdv
    distances = ((decade_averages - selected) ** 2).sum(axis="columns") ** 0.5 # Distance formula, and I learned that axis="columns" reads across columns in a row.
    
    return distances.sort_values()