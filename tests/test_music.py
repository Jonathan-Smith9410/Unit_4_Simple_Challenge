from lib.music import *

def test_empty_list_on_initialisation():
    music = Music()
    actual = music.list_tracks()
    expected = []
    assert actual == expected 

def test_single_track_edition():
    music = Music()
    music.add_tracks("Nothing Else Matters")
    actual = music.list_tracks()
    expected = ["Nothing Else Matters"]
    assert actual == expected 

