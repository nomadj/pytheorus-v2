import time
import fluidsynth

_NOTE_TO_SEMITONE = {
    "c": 0,  "c#": 1,  "db": 1,
    "d": 2,  "d#": 3,  "eb": 3,
    "e": 4,
    "f": 5,  "f#": 6,  "gb": 6,
    "g": 7,  "g#": 8,  "ab": 8,
    "a": 9,  "a#": 10, "bb": 10,
    "b": 11
}

_fs = None
_sfid = None

def _init_synth(soundfont="music_files/FluidR3_GM.sf2", program=80):
    global _fs, _sfid
    if _fs is None:
        _fs = fluidsynth.Synth()
        _fs.start()
        _sfid = _fs.sfload(soundfont)
        _fs.program_select(0, _sfid, 0, program)

def note_to_midi(note, octave=4):
    return 12 * (octave + 1) + _NOTE_TO_SEMITONE[note.lower()]

def play_notes(notes, duration=0.5, octave=4, program=80):
    _init_synth(program=program)

    for n in notes:
        midi = note_to_midi(n, octave)
        _fs.noteon(0, midi, 100)
        time.sleep(duration)
        _fs.noteoff(0, midi)

######### Music21 Grand Staff #########

from music21 import stream, note, clef, metadata
from music21 import environment
import subprocess

us = environment.UserSettings()
us['musicxmlPath'] = '/Applications/MuseScore 4.app/Contents/MacOS/mscore'

import os
import subprocess
from music21 import stream, note, clef, metadata

def show_grand_staff(notes, octave=4, outfile="grand_staff.png"):
    if os.path.exists(outfile):
        os.remove(outfile)

    score = stream.Score()
    score.insert(0, metadata.Metadata())
    score.metadata.title = ""  ## Title

    treble = stream.Part()
    bass = stream.Part()

    treble.insert(0, clef.TrebleClef())
    bass.insert(0, clef.BassClef())

    for n in notes:
        pitch = n.lower().replace("b", "-")
        treble.append(note.Note(f"{pitch}{octave}"))

    score.append(treble)
    score.append(bass)

    score.write("musicxml.png", outfile)
    subprocess.run(["open", "grand_staff-1.png"])
    
    applescript = f'''
    tell application "Preview"
        activate
        delay 0.5
        tell application "System Events"
            keystroke "f" using {{control down, command down}}
        end tell
    end tell
    '''
    subprocess.run(["osascript", "-e", applescript])


