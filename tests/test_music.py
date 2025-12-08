from lib.music import *
import pytest

def test_empty_list_on_initialisation():
    music = Music()
    actual = music.list_tracks()
    expected = []
    assert actual == expected 

def test_single_track_addition():
    music = Music()
    music.add_tracks("Nothing Else Matters")
    actual = music.list_tracks()
    expected = ["Nothing Else Matters"]
    assert actual == expected 

def test_double_track_addition():
    music = Music()
    music.add_tracks("Nothing Else Matters")
    music.add_tracks("The Unforgiven")
    actual = music.list_tracks()
    expected = ["Nothing Else Matters", "The Unforgiven"]
    assert actual == expected

def test_empty_string_raises_error():
    music = Music()
    with pytest.raises(Exception) as e:
        music.add_tracks("")
    error_message = str(e.value)
    assert error_message == "Can't add empty string"