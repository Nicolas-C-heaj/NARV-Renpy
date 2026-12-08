## Character Positioning

transform char_right:
    xalign 0.99
    yalign 1.0

transform char_left:
    xalign 0.01
    yalign 1.0


## Character Scaling

transform char_zoom:
    zoom 0.40

transform focus_zoom:
    ease 0.3 zoom 1.1

transform unfocus_zoom:
    ease 0.3 zoom 1.0


## Character Lighting

transform darkened:
    ease 0.3 matrixcolor BrightnessMatrix(-0.2)

transform normal_light:
    ease 0.3 matrixcolor BrightnessMatrix(0.0)