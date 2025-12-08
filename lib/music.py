class Music:

    def __init__(self):
        self._music_list= []
        
    
    def add_tracks(self, track):
        self._music_list.append(track)

    def list_tracks(self):
        return self._music_list