from aithing import get_user_input, check_song_explicitness
import os

def main():
    playlist_name = input("Name of playlist: ")
    user_input = get_user_input()
    is_explicit = check_song_explicitness(user_input)
    print (is_explicit)

if __name__ == "__main__":
    main()  