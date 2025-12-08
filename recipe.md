# {{PROBLEM}} Class Design Recipe

Copy this into a `recipe.md` in your project and fill it out.

## 1. Describe the Problem

As a user
So that I can keep track of my music listening
I want to add tracks I've listened to and see a list of them.


## 2. Design the Class Interface

_Include the initializer, public properties, and public methods with all parameters, return values, and side-effects._

class Music:

    def __init__(self):
        # Parameters:
        # music_list: list
        # Side effects: none
    
    def add_tracks(self, track):
        # Parameters:
        # track: string
        # Side effects: adds to music_list

    def list_tracks(self):
        # Parameters: none
        # Returns: list of music tracks (music_list)



## 3. Create Examples as Tests

_Make a list of examples of how the class will behave in different situations._

``` python
# EXAMPLE

"""
On initialisation
Does it return an empty list?
music = Music()
music.list_tracks(): => []
"""

"""
On adding a track after initialisation,
Does it return a list with one track present?
music = Music()
music.add_track("Nothing Else Matters")
music.list_tracks(): => ["Nothing Else Matters"]
"""

"""
On adding two tracks after initialisation,
Does it return a list with two tracks present?
music = Music()
music.add_track("Nothing Else Matters")
music.add_track("The Unforgiven")
music.list_tracks(): => ["Nothing Else Matters", "The Unforgiven"]
"""

"""
On adding an empty string,
Does it return an error?
music = Music()
music.add_track("")
Raises error "Can't add empty string"
"""


## 4. Implement the Behaviour

_After each test you write, follow the test-driving process of red, green, refactor to implement the behaviour._
