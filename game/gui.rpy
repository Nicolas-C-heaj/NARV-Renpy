################################################################################
## Initialization
################################################################################

## The init offset statement causes the initialization statements in this file
## to run before init statements in any other file.
init offset = -2

## Calling gui.init resets the styles to sensible default values, and sets the
## width and height of the game.
init python:
    gui.init(1920, 1080)

## Enable checks for invalid or unstable properties in screens or transforms
define config.check_conflicting_properties = True


################################################################################
## GUI Configuration Variables
################################################################################


## Colors ######################################################################
##
## The colors of text in the interface.

## An accent color used throughout the interface to label and highlight text.

define gui.accent_color = "#63B091"

## The color used for a text button when it is neither selected nor hovered.
define gui.idle_color = "#A9C3C8"

## The small color is used for small text, which needs to be brighter/darker to
## achieve the same effect.
define gui.idle_small_color = "#77A0A6"

## The color that is used for buttons and bars that are hovered.
define gui.hover_color = "#63B091"

## The color used for a text button when it is selected but not focused. A
## button is selected if it is the current screen or preference value.
define gui.selected_color = "#63B091"

## The color used for a text button when it cannot be selected.
define gui.insensitive_color = "#52696D"

## Colors used for the portions of bars that are not filled in. These are not
## used directly, but are used when re-generating bar image files.
define gui.muted_color = "#1E3A42"
define gui.hover_muted_color = "#244841"

## The colors used for dialogue and menu choice text.
define gui.text_color = "#E8F3F4"
define gui.interface_text_color = "#E8F3F4"


## Custom colors and fonts
define gui.bg_main = "#0B1618"
define gui.bg_panel = "#112126"
define gui.bg_panel_2 = "#183038"
define gui.line_dark = "#1E3A42"
define gui.line_mid = "#3D6872"
define gui.line_light = "#77A0A6"
define gui.text_primary = "#E8F3F4"
define gui.text_secondary = "#A9C3C8"
define gui.text_muted = "#6F8D93"
define gui.accent_green = "#3F8B70"
define gui.accent_green_2 = "#63B091"
define gui.accent_hover = "#244841"
define gui.suspicion_low = gui.accent_color
define gui.suspicion_mid = "#D4C477"
define gui.suspicion_high = "#D99A60"
define gui.suspicion_glow = "#D76B70"
define gui.technical_font = "fonts/IBMPlexMono-Regular.ttf"

## Suspicion Monitor Design

# Position
define gui.suspicion_xpos = 40
define gui.suspicion_yalign = 0.45

# Panel dimensions
define gui.suspicion_panel_width = 180
define gui.suspicion_panel_height = 480
define gui.suspicion_panel_border = 2

# Bar dimensions
define gui.suspicion_bar_width = 25
define gui.suspicion_bar_height = 300
define gui.suspicion_bar_xpos = 40
define gui.suspicion_bar_ypos = 75

# Typography
define gui.suspicion_label_size = 18
define gui.suspicion_value_size = 28
define gui.suspicion_scale_size = 14
define gui.suspicion_status_size = 16

# Scale
define gui.suspicion_tick_spacing = 5
define gui.suspicion_tick_width = 8
define gui.suspicion_tick_major_width = 16
define gui.suspicion_tick_thickness = 2

# Animation
define gui.suspicion_animation_speed = 0.5

# Colors
define gui.suspicion_background = gui.bg_panel
define gui.suspicion_empty = gui.bg_panel_2
define gui.suspicion_border_color = gui.line_mid
define gui.suspicion_scale_color = gui.line_light
define gui.suspicion_text_color = gui.text_secondary

# Optional elements
define gui.suspicion_show_status = True
define gui.suspicion_show_percentage = True
define gui.suspicion_dynamic_color = True

########################################################

## The font used for in-game text.
define gui.text_font = "fonts/Inter-VariableFont_opsz,wght.ttf"

## The font used for character names.
define gui.name_text_font = "fonts/Inter-VariableFont_opsz,wght.ttf"

## The font used for out-of-game text.
define gui.interface_text_font = "fonts/Inter-VariableFont_opsz,wght.ttf"

## The size of normal dialogue text.
define gui.text_size = 30

## The size of character names.
define gui.name_text_size = 20

## The size of text in the game's user interface.
define gui.interface_text_size = 26

## The size of labels in the game's user interface.
define gui.label_text_size = 36

## The size of text on the notify screen.
define gui.notify_text_size = 24

## The size of the game's title.
define gui.title_text_size = 75


## Main and Game Menus #########################################################

## The images used for the main and game menus.
define gui.main_menu_background = "gui/main_menu.png"
define gui.game_menu_background = "gui/game_menu.png"

## Scientific Main Menu

# Layout
define gui.main_panel_width = 890
define gui.main_panel_padding = 80
define gui.main_panel_border = 2

# Title
define gui.main_title_size = 110
define gui.main_title_spacing = 40
define gui.main_title_accent_width = 6
define gui.main_title_accent_height = 110

# Navigation
define gui.main_button_width = 730
define gui.main_button_height = 72
define gui.main_button_spacing = 20
define gui.main_button_text_size = 30
define gui.main_button_padding = 32

# Colors
define gui.main_background_color = gui.bg_panel_2
define gui.main_panel_color = gui.bg_main
define gui.main_panel_border_color = gui.line_mid

define gui.main_title_color = gui.text_primary
define gui.main_accent_color = gui.accent_color

define gui.main_button_background = gui.bg_panel
define gui.main_button_hover = gui.accent_hover
define gui.main_button_text_color = gui.text_primary
define gui.main_button_hover_color = gui.text_primary

# Background image
define gui.main_use_background_image = True

## Sub Menu

# Layout
define gui.game_nav_width = 450
define gui.game_nav_padding = 48
define gui.game_content_padding = 64
define gui.game_menu_border = 2

# Navigation buttons
define gui.game_nav_button_height = 74
define gui.game_nav_button_spacing = 16
define gui.game_nav_button_padding = 24

# Typography
define gui.game_menu_title_size = 64
define gui.game_nav_text_size = 30

# Colors
define gui.game_background_color = gui.bg_main
define gui.game_nav_background = gui.bg_panel
define gui.game_nav_button_background = gui.bg_panel_2
define gui.game_nav_button_hover = gui.accent_hover
define gui.game_menu_border_color = gui.line_mid
define gui.game_menu_text_color = gui.text_primary
define gui.game_menu_accent = gui.accent_color

## Settings Design

# Typography
define gui.settings_heading_size = 32
define gui.settings_text_size = 26

# Layout
define gui.settings_group_spacing = 48
define gui.settings_item_spacing = 12

# Radio buttons and checkboxes
define gui.settings_icon_idle = gui.line_light
define gui.settings_icon_selected = gui.accent_color
define gui.settings_icon_hover = gui.hover_color

# Sliders
define gui.settings_slider_width = 440
define gui.settings_slider_height = 14
define gui.settings_thumb_width = 10

# Colors
define gui.settings_heading_color = gui.accent_color
define gui.settings_text_color = gui.text_primary

define gui.settings_slider_empty = gui.bg_panel_2
define gui.settings_slider_fill = gui.accent_green
define gui.settings_slider_hover = gui.accent_color
define gui.settings_slider_thumb = gui.text_primary
define gui.settings_slider_group_width = 550

# Settings icons
define gui.settings_icon_size = 24
define gui.settings_icon_spacing = 12
define gui.settings_icon_left = 4

# Settings layout
define gui.settings_section_spacing = 64

## Confirmation Dialog

# Layout
define gui.confirm_panel_width = 800
define gui.confirm_panel_padding = 40
define gui.confirm_panel_border = 2
define gui.confirm_content_spacing = 28

# Typography
define gui.confirm_title_size = 32
define gui.confirm_message_size = 28

# Buttons
define gui.confirm_action_width = 340
define gui.confirm_action_height = 64
define gui.confirm_action_spacing = 20
define gui.confirm_action_text_size = 26

# Colors
define gui.confirm_overlay = gui.bg_main + "CC"
define gui.confirm_panel_background = gui.bg_panel
define gui.confirm_panel_border_color = gui.line_mid

define gui.confirm_title_color = gui.accent_color
define gui.confirm_message_color = gui.text_primary

define gui.confirm_action_background = gui.bg_panel_2
define gui.confirm_action_hover = gui.accent_hover
define gui.confirm_action_text_color = gui.text_primary


## Dialogue ####################################################################
##
## These variables control how dialogue is displayed on the screen one line at a
## time.

## The height of the textbox containing dialogue.
define gui.textbox_height = 220

## The placement of the textbox vertically on the screen. 0.0 is the top, 0.5 is
## center, and 1.0 is the bottom.
define gui.textbox_yalign = 0.98


## The placement of the speaking character's name, relative to the textbox.
## These can be a whole number of pixels from the left or top, or 0.5 to center.
define gui.name_xpos = 360
define gui.name_ypos = 0.05

## The horizontal alignment of the character's name. This can be 0.0 for left-
## aligned, 0.5 for centered, and 1.0 for right-aligned.
define gui.name_xalign = 0.5

## The width, height, and borders of the box containing the character's name, or
## None to automatically size it.
define gui.namebox_width = None
define gui.namebox_height = None

## The borders of the box containing the character's name, in left, top, right,
## bottom order.
define gui.namebox_borders = Borders(5, 5, 5, 5)

## If True, the background of the namebox will be tiled, if False, the
## background of the namebox will be scaled.
define gui.namebox_tile = False


## The placement of dialogue relative to the textbox. These can be a whole
## number of pixels relative to the left or top side of the textbox, or 0.5 to
## center.
define gui.dialogue_xpos = 330
define gui.dialogue_ypos = 65

## The maximum width of dialogue text, in pixels.
define gui.dialogue_width = 1460

## The horizontal alignment of the dialogue text. This can be 0.0 for left-
## aligned, 0.5 for centered, and 1.0 for right-aligned.
define gui.dialogue_text_xalign = 0.0

## Scientific Dialogue Design

# Dialogue panel
define gui.dialogue_panel_width = 1200
define gui.dialogue_panel_height = 220
define gui.dialogue_panel_bottom = 40
define gui.dialogue_panel_padding = 40
define gui.dialogue_panel_opacity = "F5"
define gui.dialogue_panel_image = "gui/textbox.png"

# Panel border
define gui.dialogue_panel_border = 2

# Folder Name
define gui.folder_name_xpos = 40
define gui.folder_name_ypos = 15
define gui.folder_name_size = 24
define gui.folder_name_color = "#181818"

# Folder Dialogue
define gui.folder_dialogue_xpos = 40
define gui.folder_dialogue_ypos = 78
define gui.folder_dialogue_right_padding = 40
define gui.folder_dialogue_color = "#181818"


## Buttons #####################################################################
##
## These variables, along with the image files in gui/button, control aspects of
## how buttons are displayed.

## The width and height of a button, in pixels. If None, Ren'Py computes a size.
define gui.button_width = None
define gui.button_height = None

## The borders on each side of the button, in left, top, right, bottom order.
define gui.button_borders = Borders(6, 6, 6, 6)

## If True, the background image will be tiled. If False, the background image
## will be linearly scaled.
define gui.button_tile = False

## The font used by the button.
define gui.button_text_font = gui.interface_text_font

## The size of the text used by the button.
define gui.button_text_size = gui.interface_text_size

## The color of button text in various states.
define gui.button_text_idle_color = gui.idle_color
define gui.button_text_hover_color = gui.hover_color
define gui.button_text_selected_color = gui.selected_color
define gui.button_text_insensitive_color = gui.insensitive_color

## The horizontal alignment of the button text. (0.0 is left, 0.5 is center, 1.0
## is right).
define gui.button_text_xalign = 0.0


## These variables override settings for different kinds of buttons. Please see
## the gui documentation for the kinds of buttons available, and what each is
## used for.
##
## These customizations are used by the default interface:

define gui.radio_button_borders = Borders(27, 6, 6, 6)

define gui.check_button_borders = Borders(27, 6, 6, 6)

define gui.confirm_button_text_xalign = 0.5

define gui.page_button_borders = Borders(15, 6, 15, 6)

define gui.quick_button_borders = Borders(15, 6, 15, 0)
define gui.quick_button_text_size = 21
define gui.quick_button_text_idle_color = gui.idle_small_color
define gui.quick_button_text_selected_color = gui.accent_color

## Custom Menu

# Position
define gui.hud_margin_x = 40
define gui.hud_margin_y = 30

# Dimensions
define gui.hud_button_width = 80
define gui.hud_button_height = 60
define gui.hud_auto_width = 130
define gui.hud_button_spacing = 10
define gui.hud_button_border = 2

# Typography
define gui.hud_text_size = 22
define gui.hud_icon_size = 32

# Colors
define gui.hud_background = gui.bg_panel
define gui.hud_hover_background = gui.accent_hover
define gui.hud_border_color = gui.line_mid
define gui.hud_text_color = gui.text_secondary
define gui.hud_active_color = gui.accent_color

## Scientific System Menu

# Dimensions
define gui.system_menu_width = 650
define gui.system_menu_padding = 32
define gui.system_menu_border = 2

# Buttons
define gui.system_menu_button_height = 72
define gui.system_menu_button_spacing = 12
define gui.system_menu_button_padding = 24

# Typography
define gui.system_menu_title_size = 42
define gui.system_menu_text_size = 28

# Colors
define gui.system_menu_background = gui.bg_panel
define gui.system_menu_border_color = gui.line_mid
define gui.system_menu_overlay = gui.bg_main + "E6"

define gui.system_menu_button_background = gui.bg_panel_2
define gui.system_menu_button_hover = gui.accent_hover

define gui.system_menu_text_color = gui.text_primary
define gui.system_menu_accent = gui.accent_color

## You can also add your own customizations, by adding properly-named variables.
## For example, you can uncomment the following line to set the width of a
## navigation button.

# define gui.navigation_button_width = 250


## Choice Buttons ##############################################################
##
## Choice buttons are used in the in-game menus.

define gui.choice_button_width = 532
define gui.choice_button_height = 147
define gui.choice_button_tile = False
define gui.choice_button_borders = Borders(30, 8, 30, 8)
define gui.choice_button_text_font = gui.text_font
define gui.choice_button_text_size = 28
define gui.choice_button_text_xalign = 0.5
define gui.choice_button_text_yalign = 0.5
define gui.choice_button_text_idle_color = "#181818"
define gui.choice_button_text_hover_color = gui.text_primary
define gui.choice_button_text_insensitive_color = "#7070707f"

# Choice Button Images
define gui.choice_idle_image = "gui/button/choice_idle_background.png"
define gui.choice_hover_image = "gui/button/choice_hover_background.png"


## File Slot Buttons ###########################################################
##
## A file slot button is a special kind of button. It contains a thumbnail
## image, and text describing the contents of the save slot. A save slot uses
## image files in gui/button, like the other kinds of buttons.

## The save slot button.
define gui.slot_button_width = 380
define gui.slot_button_height = 280
define gui.slot_button_borders = Borders(15, 15, 15, 15)
define gui.slot_button_text_size = 18
define gui.slot_button_text_xalign = 0.5
define gui.slot_button_text_idle_color = gui.text_secondary
define gui.slot_button_text_selected_idle_color = gui.accent_color
define gui.slot_button_text_selected_hover_color = gui.hover_color

## The width and height of thumbnails used by the save slots.
define config.thumbnail_width = 320
define config.thumbnail_height = 180

## The number of columns and rows in the grid of save slots.
define gui.file_slot_cols = 3
define gui.file_slot_rows = 2

## Save and Load Design

# Slot design
define gui.slot_background = gui.bg_panel
define gui.slot_hover_background = gui.accent_hover
define gui.slot_border_color = gui.line_mid
define gui.slot_hover_border_color = gui.accent_color

define gui.slot_border = 2
define gui.slot_padding = 12
define gui.slot_content_spacing = 6

# Page navigation
define gui.save_page_button_width = 64
define gui.save_page_button_height = 50
define gui.save_page_button_text_size = 22

define gui.save_page_background = gui.bg_panel
define gui.save_page_hover = gui.accent_hover
define gui.save_page_selected = gui.accent_green

# Sync button
define gui.sync_button_width = 280
define gui.sync_button_height = 50
define gui.sync_button_text_size = 22
define gui.sync_button_spacing = 20


## Positioning and Spacing #####################################################
##
## These variables control the positioning and spacing of various user interface
## elements.

## The position of the left side of the navigation buttons, relative to the left
## side of the screen.
define gui.navigation_xpos = 60

## The vertical position of the skip indicator.
define gui.skip_ypos = 15

## The vertical position of the notify screen.
define gui.notify_ypos = 68

## The spacing between menu choices.
define gui.choice_spacing = 12
define gui.navigation_xpos = 60

## The vertical position of the skip indicator.
define gui.skip_ypos = 15

## The vertical position of the notify screen.
define gui.notify_ypos = 68

## The spacing between menu choices.
define gui.choice_spacing = 33

## The vertical position of the skip indicator.
define gui.skip_ypos = 15

## The vertical position of the notify screen.
define gui.notify_ypos = 68

## The spacing between menu choices.
define gui.choice_spacing = 33

## Buttons in the navigation section of the main and game menus.
define gui.navigation_spacing = 6

## Controls the amount of spacing between preferences.
define gui.pref_spacing = 15

## Controls the amount of spacing between preference buttons.
define gui.pref_button_spacing = 0

## The spacing between file page buttons.
define gui.page_spacing = 8

## The spacing between file slots.
define gui.slot_spacing = 24

## The position of the main menu text.
define gui.main_menu_text_xalign = 1.0


## Frames ######################################################################
##
## These variables control the look of frames that can contain user interface
## components when an overlay or window is not present.

## Generic frames.
define gui.frame_borders = Borders(6, 6, 6, 6)

## The frame that is used as part of the confirm screen.
define gui.confirm_frame_borders = Borders(60, 60, 60, 60)

## The frame that is used as part of the skip screen.
define gui.skip_frame_borders = Borders(24, 8, 75, 8)

## The frame that is used as part of the notify screen.
define gui.notify_frame_borders = Borders(24, 8, 60, 8)

## Should frame backgrounds be tiled?
define gui.frame_tile = False


## Bars, Scrollbars, and Sliders ###############################################
##
## These control the look and size of bars, scrollbars, and sliders.
##
## The default GUI only uses sliders and vertical scrollbars. All of the other
## bars are only used in creator-written screens.

## The height of horizontal bars, scrollbars, and sliders. The width of vertical
## bars, scrollbars, and sliders.
define gui.bar_size = 10
define gui.scrollbar_size = 18
define gui.slider_size = 38
define gui.scrollbar_background = gui.bg_panel_2
define gui.scrollbar_thumb_color = gui.accent_green
define gui.scrollbar_hover_color = gui.accent_color
define gui.scrollbar_mobile_size = 24

## True if bar images should be tiled. False if they should be linearly scaled.
define gui.bar_tile = False
define gui.scrollbar_tile = False
define gui.slider_tile = False

## Horizontal borders.
define gui.bar_borders = Borders(6, 6, 6, 6)
define gui.scrollbar_borders = Borders(6, 6, 6, 6)
define gui.slider_borders = Borders(6, 6, 6, 6)

## Vertical borders.
define gui.vbar_borders = Borders(6, 6, 6, 6)
define gui.vscrollbar_borders = Borders(6, 6, 6, 6)
define gui.vslider_borders = Borders(6, 6, 6, 6)

## What to do with unscrollable scrollbars in the game menu. "hide" hides them,
## while None shows them.
define gui.unscrollable = "hide"


## History #####################################################################
##
## The history screen displays dialogue that the player has already dismissed.

## The number of blocks of dialogue history Ren'Py will keep.
define config.history_length = 250

## The height of a history screen entry, or None to make the height variable at
## the cost of performance.
define gui.history_height = None

## Additional space to add between history screen entries.
define gui.history_spacing = 16

## The position, width, and alignment of the label giving the name of the
## speaking character.
define gui.history_name_xpos = 233
define gui.history_name_ypos = 0
define gui.history_name_width = 233
define gui.history_name_xalign = 1.0

## The position, width, and alignment of the dialogue text.
define gui.history_text_xpos = 255
define gui.history_text_ypos = 3
define gui.history_text_width = 1110
define gui.history_text_xalign = 0.0

## Custom History Design

# Layout
define gui.history_panel_padding = 24
define gui.history_panel_border = 2
define gui.history_content_spacing = 12

# Name accent
define gui.history_accent_width = 4
define gui.history_accent_height = 28
define gui.history_accent_spacing = 8

# Typography
define gui.history_name_size = 26
define gui.history_dialogue_size = 28

# Colors
define gui.history_panel_color = gui.bg_panel
define gui.history_border_color = gui.line_dark
define gui.history_name_color = gui.accent_color
define gui.history_dialogue_color = gui.text_color


## NVL-Mode ####################################################################
##
## The NVL-mode screen displays the dialogue spoken by NVL-mode characters.

## The borders of the background of the NVL-mode background window.
define gui.nvl_borders = Borders(0, 15, 0, 30)

## The maximum number of NVL-mode entries Ren'Py will display. When more entries
## than this are to be show, the oldest entry will be removed.
define gui.nvl_list_length = 6

## The height of an NVL-mode entry. Set this to None to have the entries
## dynamically adjust height.
define gui.nvl_height = 173

## The spacing between NVL-mode entries when gui.nvl_height is None, and between
## NVL-mode entries and an NVL-mode menu.
define gui.nvl_spacing = 15

## The position, width, and alignment of the label giving the name of the
## speaking character.
define gui.nvl_name_xpos = 645
define gui.nvl_name_ypos = 0
define gui.nvl_name_width = 225
define gui.nvl_name_xalign = 1.0

## The position, width, and alignment of the dialogue text.
define gui.nvl_text_xpos = 675
define gui.nvl_text_ypos = 12
define gui.nvl_text_width = 885
define gui.nvl_text_xalign = 0.0

## The position, width, and alignment of nvl_thought text (the text said by the
## nvl_narrator character.)
define gui.nvl_thought_xpos = 360
define gui.nvl_thought_ypos = 0
define gui.nvl_thought_width = 1170
define gui.nvl_thought_xalign = 0.0

## The position of nvl menu_buttons.
define gui.nvl_button_xpos = 675
define gui.nvl_button_xalign = 0.0


## Localization ################################################################

## This controls where a line break is permitted. The default is suitable
## for most languages. A list of available values can be found at https://
## www.renpy.org/doc/html/style_properties.html#style-property-language

define gui.language = "unicode"


################################################################################
## Mobile devices
################################################################################

init python:

    ## This increases the size of the quick buttons to make them easier to touch
    ## on tablets and phones.
    @gui.variant
    def touch():

        gui.quick_button_borders = Borders(60, 21, 60, 0)

    ## This changes the size and spacing of various GUI elements to ensure they
    ## are easily visible on phones.
    @gui.variant
    def small():

        ## Font sizes.
        gui.text_size = 45
        gui.name_text_size = 26
        gui.notify_text_size = 38
        gui.interface_text_size = 45
        gui.button_text_size = 45
        gui.label_text_size = 51

        ## Adjust the location of the textbox.
        gui.textbox_height = 278
        gui.name_xpos = 120
        gui.dialogue_xpos = 135
        gui.dialogue_width = 1650

        ## Change the size and spacing of various things.
        gui.slider_size = 54

        gui.choice_button_width = 1860
        gui.choice_button_text_size = 45

        gui.navigation_spacing = 30
        gui.pref_button_spacing = 15

        gui.history_height = 285
        gui.history_text_width = 1035

        gui.quick_button_text_size = 30

        ## File button layout.
        gui.file_slot_cols = 2
        gui.file_slot_rows = 2

        ## NVL-mode.
        gui.nvl_height = 255

        gui.nvl_name_width = 458
        gui.nvl_name_xpos = 488

        gui.nvl_text_width = 1373
        gui.nvl_text_xpos = 518
        gui.nvl_text_ypos = 8

        gui.nvl_thought_width = 1860
        gui.nvl_thought_xpos = 30

        gui.nvl_button_width = 1860
        gui.nvl_button_xpos = 30
