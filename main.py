################################
###### Pytheorus Lesson 0 ######
################################
from pytheorus import chromatic_scale
from music_utils import play_notes, show_grand_staff

def main():
    melody = ["c", "a", "g", "f", "g", "a", "f", "f", "f", "f#", "f#", "f#", "g", "c", "c", "c"]
    show_grand_staff(melody)
    play_notes(melody, program=69)

if __name__ == "__main__":
    print("Main name:", __name__)
    main()
