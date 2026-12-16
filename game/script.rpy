# The script of the game goes in this file.


init python:
    renpy.music.register_channel(
        "ambiance", mixer="sfx", loop=True
    )

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define e = Character("Victor")

default suspicion = 0

# The game starts here.

label start:

    # Scene 01

    show screen suspicion_bar

    scene couloir

    play ambiance hallway fadein 2.0

    show viktor neutral at char_right, char_zoom, focus_zoom, normal_light

    v "Good morning! I hope I am not late for our meeting?"


    show viktor neutral at char_right, char_zoom, unfocus_zoom, darkened
    show boss malicious at char_left, char_zoom, focus_zoom, normal_light

    b "Vikor! I was waiting for you. Why are you late?"

    stop ambiance fadeout 2.0
    play music ketsa_reclaimed fadein 2.0

    show boss malicious at char_left, char_zoom, unfocus_zoom, darkened
    show viktor neutral at char_right, char_zoom, focus_zoom, normal_light

    v "I was visiting my brother. I'm sorry."

    show viktor neutral at char_right, char_zoom, unfocus_zoom, darkened
    show boss malicious at char_left, char_zoom, focus_zoom, normal_light

    b "Let's go into my office to talk."

    hide viktor
    hide boss
    with Dissolve(0.8)

    play sound "<from 0 to 3>audio/sfx/footsteps.ogg"
    queue sound door_closing

    pause 4

    jump bureau

