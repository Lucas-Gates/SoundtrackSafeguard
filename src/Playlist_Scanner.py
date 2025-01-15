import requests
import base64
from OpenAI_app import OpenAI_app
# import cProfile
# import pstats
# import io

class Playlist_Scanner:
    def __init__(self, playlist_link):
        self.playlist_id = self.get_playlist_id(playlist_link)

        self.client_id = "b9387b2f8b6943bca874255624b5015e"
        self.client_secret = "99017979af3d4d3f94d13392e97586a5"
        
        self.access_token = self.get_access_token()
        
        self.playlist_data = self.get_playlist(self.playlist_id)
        self.tracks, self.artists = self.track_list(self.playlist_data)
        
    def get_playlist_id(self, playlist_link):
        playlist_id = playlist_link.split('/')[-1] 
        return playlist_id    
    
    def get_access_token(self):
        auth_url = 'https://accounts.spotify.com/api/token'
        auth_header = base64.b64encode(f"{self.client_id}:{self.client_secret}".encode()).decode()
        auth_data = {'grant_type': 'client_credentials'}
        headers = {'Authorization': f'Basic {auth_header}'}
        response = requests.post(auth_url, headers=headers, data=auth_data)
        response_data = response.json()
        return response_data['access_token']
    
    def get_playlist(self, playlist_id):
        playlist_url = f'https://api.spotify.com/v1/playlists/{playlist_id}'
        headers = {'Authorization': f'Bearer {self.access_token}'}
        response = requests.get(playlist_url, headers=headers)
        return response.json()
    
    def track_list(self, playlist_data):
        track_list = []
        artist_list = []
        for item in playlist_data['tracks']['items']:
            track = item['track']
            track_list.append(track['name'])
            artist_list.append(track['artists'][0]['name'])
        return track_list, artist_list
    
    def get_track_list(self):
        return self.tracks
    
    def playlist_explicitness(self):
        track_list = self.tracks
        explicit = False
        explicit_tracks = []
        for track in track_list:
            query = OpenAI_app(track, self.artists[track_list.index(track)])
            
            if query.check_song_explicitness():
                explicit = True
                explicit_tracks.append(track)
        if None in explicit_tracks:
            return explicit, "No explicit tracks"
        if explicit:
            return explicit, explicit_tracks
                
    
    def print_display_playlist(self, playlist_data):
        print(f"Playlist Name: {playlist_data['name']}")
        print(f"Description: {playlist_data['description']}")
        print("Tracks:")
        for item in playlist_data['tracks']['items']:
            track = item['track']
            print(f"{track['name']} by {', '.join(artist['name'] for artist in track['artists'])}")
    









def main():
    playlist_id = "https://open.spotify.com/playlist/7EnIitpBIDp8hbqoaOWfQO?si=85b0d98667764c24"
    scanner = Playlist_Scanner(playlist_id)
    print(scanner.playlist_explicitness())
    
    
if __name__ == "__main__":
    # pr = cProfile.Profile()
    # pr.enable()
    
    main()
    
    # pr.disable()
    # s = io.StringIO()
    # ps = pstats.Stats(pr, stream=s).sort_stats(pstats.SortKey.CUMULATIVE)
    # ps.print_stats()
    # print(s.getvalue())
    
#https://open.spotify.com/playlist/7l4sdtYsHVypensTVz8rb3?si=a66c307bd2664086