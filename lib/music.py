class Music:

    def __init__(self):
        self._music_list= []
            
    def add_tracks(self, track):
        if track == "":
            raise Exception("Can't add empty string")
        self._music_list.append(track)

    def list_tracks(self):
        return self._music_list