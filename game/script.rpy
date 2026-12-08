# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define e = Character("Victor")

default suspicion = 0


# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg room

    # Scene 01

    show screen suspicion_bar

    scene couloir

    # Viktor speaks

    show victor at char_right, char_zoom, focus_zoom, normal_light

    v "Salut boss ! Comment ça va ?"

    # Boss speaks

    show victor at char_right, char_zoom, unfocus_zoom, darkened
    show boss at char_left, char_zoom, focus_zoom, normal_light

    b "Salut Victor ! Ça va bien, merci. Et toi ?"

    # Viktor speaks

    show boss at char_left, char_zoom, unfocus_zoom, darkened
    show victor at char_right, char_zoom, focus_zoom, normal_light

    v "Ça va aussi. Tu veux prendre un café ?"

    show boss at char_left, char_zoom, unfocus_zoom, normal_light

    jump couloir

