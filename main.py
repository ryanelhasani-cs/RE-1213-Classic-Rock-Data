"""Search for a song and compare it with the average of each decade."""
import pandas as pd
from analysis import compare_song_decades
from data import load_songs
from user import get_user_input


def main():
    songs = load_songs()
    while True:
        song = get_user_input(songs)
        if song is None:
            return
        try:
            distances = compare_song_decades(songs, song)
        except ValueError as error:
            print(f"Cannot compare this song: {error}")
            return

        print(f"\nSong: {song['Track']} — {song['Artist']}")
        print(f"Closest match: {int(distances.index[0])}s")
        print("The smaller the distance, the closer the song is to the decade's average.")
        print("Rough guide:")
        print("0: Perfect match and represntative of the decade")
        print("0 - 1: Very close")
        print("1 - 2: Fairly close")
        print("2 - 3: Moderately different")
        print("3 - 4: Noticeably different")
        print("4 +  : Yeah that's an outlier")
        print("\nClosest decades:")
        for decade, distance in distances.head(3).items():
            print(f"  {int(decade)}s: {distance:.2f}")
        if pd.isna(song["Decade"]):
            print("\nActual decade: unknown")
        else:
            actual = int(song["Decade"])
            if actual in distances.index:
                print(f"\nDistance from actual decade: {distances.loc[actual]:.2f}")
            else:
                print("\nDistance from actual decade: unavailable")
            print(f"Actual decade: {actual}s")
        again = input("\nSearch again? (y/n): ").strip().casefold()
        if again != "y":
            return


if __name__ == "__main__":
    main()
