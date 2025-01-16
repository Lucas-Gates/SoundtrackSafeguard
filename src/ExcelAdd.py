import os
from OpenAI_app import OpenAI_app
from Song import Song
from Spotify_Song_Adder import SpotifyApp

# Read the file and create a 3D list of songs
songs = []

def get_songs():
    songs = []
    file_path = os.path.join(os.getcwd(), "assets\\data\\current_excel_data.txt")

    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            for line in file:
                parts = line.strip().split('\t')
                if len(parts) == 2:
                    title, artist = parts
                    songs.append([title, artist])
                else:
                    print(f"Skipping malformed line: {line.strip()}")
    except FileNotFoundError:
        print(f"File not found: {file_path}")
    except UnicodeDecodeError as e:
        print(f"Encoding error: {e}")
    except Exception as e:
        print(f"An error occurred while reading the file: {e}")

    return songs

def add_all_songs(song_lst):
    for song in song_lst:
        query = OpenAI_app(song[0], song[1])
        is_explicit = query.check_song_explicitness()
        if not is_explicit:
            song_obj = Song(song[0], song[1], playlist_name="Data and AI Spring 2025")
            app = SpotifyApp(song_obj)
            app.run()
        
