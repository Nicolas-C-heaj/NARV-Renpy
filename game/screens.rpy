################################################################################
## Initialization
################################################################################

init offset = -1


################################################################################
## Styles
################################################################################

style default:
    properties gui.text_properties()
    language gui.language

style input:
    properties gui.text_properties("input", accent=True)
    adjust_spacing False

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")


style button:
    properties gui.button_properties("button")

style button_text is gui_text:
    properties gui.text_properties("button")
    yalign 0.5


style label_text is gui_text:
    properties gui.text_properties("label", accent=True)

style prompt_text is gui_text:
    properties gui.text_properties("prompt")


style bar:
    ysize gui.bar_size
    left_bar Frame("gui/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    xsize gui.bar_size
    top_bar Frame("gui/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:

    ysize gui.scrollbar_size

    base_bar Solid(gui.scrollbar_background)

    thumb Solid(gui.scrollbar_thumb_color)
    hover_thumb Solid(gui.scrollbar_hover_color)

    thumb_shadow None

    left_gutter 0
    right_gutter 0

    unscrollable "hide"


style vscrollbar:

    xsize gui.scrollbar_size

    base_bar Solid(gui.scrollbar_background)

    thumb Solid(gui.scrollbar_thumb_color)
    hover_thumb Solid(gui.scrollbar_hover_color)

    thumb_shadow None

    top_gutter 0
    bottom_gutter 0

    unscrollable "hide"

style slider:
    ysize gui.slider_size
    base_bar Frame("gui/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/slider/horizontal_[prefix_]thumb.png"

style vslider:
    xsize gui.slider_size
    base_bar Frame("gui/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/slider/vertical_[prefix_]thumb.png"


style frame:
    padding gui.frame_borders.padding
    background Frame("gui/frame.png", gui.frame_borders, tile=gui.frame_tile)



################################################################################
## In-game screens
################################################################################


## Say screen ##################################################################
##
## The say screen is used to display dialogue to the player. It takes two
## parameters, who and what, which are the name of the speaking character and
## the text to be displayed, respectively. (The who parameter can be None if no
## name is given.)
##
## This screen must create a text displayable with id "what", as Ren'Py uses
## this to manage text display. It can also create displayables with id "who"
## and id "window" to apply style properties.
##
## https://www.renpy.org/doc/html/screen_special.html#say



screen say(who, what):

    fixed:

        xalign 0.5
        yalign 1.0
        yoffset -gui.dialogue_panel_bottom

        xsize gui.dialogue_panel_width
        ysize gui.dialogue_panel_height

        # Folder background
        window:

            id "window"

            xysize (
                gui.dialogue_panel_width,
                gui.dialogue_panel_height
            )

            background Transform(
                "gui/textbox.png",
                xysize=(
                    gui.dialogue_panel_width,
                    gui.dialogue_panel_height
                )
            )

            padding (0, 0)

            # Dialogue text
            text what:

                id "what"

                font gui.text_font
                size gui.text_size
                color gui.folder_dialogue_color

                xpos gui.folder_dialogue_xpos
                ypos gui.folder_dialogue_ypos

                xmaximum (
                    gui.dialogue_panel_width
                    - gui.folder_dialogue_xpos
                    - gui.folder_dialogue_right_padding
                )

                xanchor 0.0
                yanchor 0.0

                # Character name
        if who is not None:

            text who:

                id "who"

                font gui.name_text_font
                size gui.folder_name_size
                color gui.folder_name_color

                bold True

                xpos gui.folder_name_xpos
                ypos gui.folder_name_ypos

                xanchor 0.0
                yanchor 0.0

    if not renpy.variant("small"):
        add SideImage() xalign 0.0 yalign 1.0


## Make the namebox available for styling through the Character object.
init python:
    config.character_id_prefixes.append('namebox')

style window is default
style say_label is default
style say_dialogue is default
style say_thought is say_dialogue

style namebox is default
style namebox_label is say_label


style window:
    xalign 0.5
    xfill True
    yalign gui.textbox_yalign
    ysize gui.textbox_height

    background Image("gui/textbox.png", xalign=0.5, yalign=1.0)

style namebox:
    xpos gui.name_xpos
    xanchor gui.name_xalign
    xsize gui.namebox_width
    ypos gui.name_ypos
    ysize gui.namebox_height

    background Frame("gui/namebox.png", gui.namebox_borders, tile=gui.namebox_tile, xalign=gui.name_xalign)
    padding gui.namebox_borders.padding

style say_label:
    properties gui.text_properties("name", accent=True)
    xalign gui.name_xalign
    yalign 0.5

style say_dialogue:
    properties gui.text_properties("dialogue")

    xpos gui.dialogue_xpos
    xsize gui.dialogue_width
    ypos gui.dialogue_ypos

    adjust_spacing False

## Input screen ################################################################
##
## This screen is used to display renpy.input. The prompt parameter is used to
## pass a text prompt in.
##
## This screen must create an input displayable with id "input" to accept the
## various input parameters.
##
## https://www.renpy.org/doc/html/screen_special.html#input

screen input(prompt):
    style_prefix "input"

    window:

        vbox:
            xanchor gui.dialogue_text_xalign
            xpos gui.dialogue_xpos
            xsize gui.dialogue_width
            ypos gui.dialogue_ypos

            text prompt style "input_prompt"
            input id "input"

style input_prompt is default

style input_prompt:
    xalign gui.dialogue_text_xalign
    properties gui.text_properties("input_prompt")

style input:
    xalign gui.dialogue_text_xalign
    xmaximum gui.dialogue_width


## Choice screen ###############################################################
##
## This screen is used to display the in-game choices presented by the menu
## statement. The one parameter, items, is a list of objects, each with caption
## and action fields.
##
## https://www.renpy.org/doc/html/screen_special.html#choice


screen choice(items):
    style_prefix "choice"

    vbox:
        xalign 0.5
        yalign 1.0
        yoffset -450
        spacing gui.choice_spacing

        for i in items:

            textbutton i.caption:

                action i.action

                xsize gui.choice_button_width
                ysize gui.choice_button_height

                background Transform(
                    gui.choice_idle_image,
                    xysize=(
                        gui.choice_button_width,
                        gui.choice_button_height
                    )
                )

                hover_background Transform(
                    gui.choice_hover_image,
                    xysize=(
                        gui.choice_button_width,
                        gui.choice_button_height
                    )
                )

                text_color gui.choice_button_text_idle_color
                text_hover_color gui.choice_button_text_hover_color
                text_size gui.choice_button_text_size
                text_xalign gui.choice_button_text_xalign
                text_yalign 0.5



style choice_vbox is vbox
style choice_button is button
style choice_button_text is button_text

style choice_vbox:
    xalign 0.5
    ypos 405
    yanchor 0.5

    spacing gui.choice_spacing

style choice_button is default:
    properties gui.button_properties("choice_button")

style choice_button_text is default:
    properties gui.text_properties("choice_button")


## Quick Menu screen ###########################################################
##
## The quick menu is displayed in-game to provide easy access to the out-of-game
## menus.

screen quick_menu():

    zorder 100

    if quick_menu:

        # Top left buttons
        hbox:

            xpos gui.hud_margin_x
            ypos gui.hud_margin_y

            spacing gui.hud_button_spacing

            # Skip button
            use scientific_hud_button(
                ">>",
                Skip(),
                gui.hud_button_width,
                gui.hud_icon_size
            )

        # Top right menu button
        hbox:

            xalign 1.0
            xoffset -gui.hud_margin_x
            ypos gui.hud_margin_y

            use scientific_hud_button(
                "MENU",
                ShowMenu("scientific_menu"),
                gui.hud_button_width,
                gui.hud_icon_size
            )

screen scientific_hud_button(label, button_action, width, font_size):

    button:

        action button_action

        xysize (width, gui.hud_button_height)

        background Solid(gui.hud_border_color)
        hover_background Solid(gui.hud_active_color)
        selected_background Solid(gui.hud_active_color)

        padding (gui.hud_button_border, gui.hud_button_border)

        frame:

            xfill True
            yfill True

            background Solid(
                gui.hud_hover_background
                if button_action.get_selected()
                else gui.hud_background
            )

            padding (0, 0)

            if label == "MENU":

                vbox:

                    xalign 0.5
                    yalign 0.5
                    spacing 6

                    for i in range(3):

                        add Solid(gui.hud_text_color):

                            xsize 32
                            ysize 4

            else:

                text label:

                    font gui.interface_text_font
                    size font_size

                    color (
                        gui.hud_active_color
                        if button_action.get_selected()
                        else gui.hud_text_color
                    )

                    xalign 0.5
                    yalign 0.5

## This code ensures that the quick_menu screen is displayed in-game, whenever
## the player has not explicitly hidden the interface.
init python:
    config.overlay_screens.append("quick_menu")

default quick_menu = True

style quick_menu is hbox
style quick_button is default
style quick_button_text is button_text

style quick_menu:
    xalign 0.5
    yalign 1.0

style quick_button:
    properties gui.button_properties("quick_button")

style quick_button_text:
    properties gui.text_properties("quick_button")


################################################################################
## Main and Game Menu Screens
################################################################################

## Navigation screen ###########################################################
##
## This screen is included in the main and game menus, and provides navigation
## to other menus, and to start the game.

screen navigation():

    vbox:

        xpos gui.game_nav_padding
        ypos 240

        spacing gui.game_nav_button_spacing

        if main_menu:

            use scientific_nav_button(
                "New Game", Start()
            )

        else:

            use scientific_nav_button(
                "Save", ShowMenu("save")
            )

            use scientific_nav_button(
                "History", ShowMenu("history")
            )

        use scientific_nav_button(
            "Load", ShowMenu("load")
        )

        use scientific_nav_button(
            "Settings", ShowMenu("preferences")
        )

        use scientific_nav_button(
            "About", ShowMenu("about")
        )

        if not main_menu:

            use scientific_nav_button(
                "Main Menu", MainMenu()
            )

        # Help on supported platforms
        if renpy.variant("pc") or (
            renpy.variant("web")
            and not renpy.variant("mobile")
        ):

            use scientific_nav_button(
                "Help", ShowMenu("help")
            )

        # Quit on desktop
        if renpy.variant("pc"):

            use scientific_nav_button(
                "Quit", Quit(confirm=not main_menu)
            )

screen scientific_nav_button(label, button_action):

    textbutton label:

        action button_action

        xsize (
            gui.game_nav_width
            - gui.game_nav_padding * 2
        )

        ysize gui.game_nav_button_height

        background Solid(
            gui.game_nav_button_background
        )

        hover_background Solid(
            gui.game_nav_button_hover
        )

        selected_background Solid(
            gui.game_nav_button_hover
        )

        text_font gui.interface_text_font
        text_size gui.game_nav_text_size

        text_color gui.game_menu_text_color

        text_xalign 0.0
        text_yalign 0.5

        padding (
            gui.game_nav_button_padding, 0
        )

style navigation_button is gui_button
style navigation_button_text is gui_button_text

style navigation_button:
    size_group "navigation"
    properties gui.button_properties("navigation_button")

style navigation_button_text:
    properties gui.text_properties("navigation_button")


## Main Menu screen ############################################################
##
## Used to display the main menu when Ren'Py starts.
##
## https://www.renpy.org/doc/html/screen_special.html#main-menu


screen main_menu():

    tag menu

    # Background
    add Solid(gui.main_background_color)

    if gui.main_use_background_image:

        add gui.main_menu_background:

            xpos gui.main_panel_width
            ypos 0

            xysize (
                config.screen_width - gui.main_panel_width,
                config.screen_height
            )

            fit "cover"

    # Left navigation panel
    frame:

        xpos 0
        ypos 0

        xsize gui.main_panel_width
        ysize config.screen_height

        background Solid(gui.main_panel_color)
        padding (0, 0)

        fixed:

            # Right border
            add Solid(gui.main_panel_border_color):

                xpos (
                    gui.main_panel_width
                    - gui.main_panel_border
                )

                ypos 0

                xsize gui.main_panel_border
                ysize config.screen_height

            # Main content
            vbox:

                xpos gui.main_panel_padding
                ypos 130

                spacing gui.main_title_spacing

                # Game title
                hbox:

                    spacing 24

                    add Solid(gui.main_accent_color):

                        xsize gui.main_title_accent_width
                        ysize gui.main_title_accent_height
                        yalign 0.5

                    text config.name:

                        font gui.name_text_font
                        size gui.main_title_size
                        color gui.main_title_color

                        bold True
                        yalign 0.5

                # Separator
                add Solid(gui.line_mid):

                    xsize gui.main_button_width
                    ysize 2

                # Navigation buttons
                vbox:

                    spacing gui.main_button_spacing

                    use scientific_main_button(
                        "New Game", Start()
                    )

                    use scientific_main_button(
                        "Continue", Continue()
                    )

                    use scientific_main_button(
                        "Load Game", ShowMenu("load")
                    )

                    use scientific_main_button(
                        "Settings", ShowMenu("preferences")
                    )

                    use scientific_main_button(
                        "About", ShowMenu("about")
                    )

                    use scientific_main_button(
                        "Quit", Quit(confirm=True)
                    )

            # Version
            text "VERSION [config.version]":

                xpos gui.main_panel_padding
                yalign 1.0
                yoffset -50

                font gui.technical_font
                size 18
                color gui.text_secondary

screen scientific_main_button(label, button_action):

    textbutton label:

        action button_action

        xsize gui.main_button_width
        ysize gui.main_button_height

        background Solid(gui.main_button_background)

        hover_background Solid(gui.main_button_hover)

        text_font gui.interface_text_font
        text_size gui.main_button_text_size

        text_color gui.main_button_text_color
        text_hover_color gui.main_button_hover_color
        text_insensitive_color gui.insensitive_color

        text_xalign 0.0
        text_yalign 0.5

        padding (gui.main_button_padding, 0)

style main_menu_frame is empty
style main_menu_vbox is vbox
style main_menu_text is gui_text
style main_menu_title is main_menu_text
style main_menu_version is main_menu_text

style main_menu_frame:
    xsize 420
    yfill True

    background "gui/overlay/main_menu.png"

style main_menu_vbox:
    xalign 1.0
    xoffset -30
    xmaximum 1200
    yalign 1.0
    yoffset -30

style main_menu_text:
    properties gui.text_properties("main_menu", accent=True)

style main_menu_title:
    properties gui.text_properties("title")

style main_menu_version:
    properties gui.text_properties("version")


## Game Menu screen ############################################################
##
## This lays out the basic common structure of a game menu screen. It's called
## with the screen title, and displays the background, title, and navigation.
##
## The scroll parameter can be None, or one of "viewport" or "vpgrid".
## This screen is intended to be used with one or more children, which are
## transcluded (placed) inside it.


screen game_menu(title, scroll=None, yinitial=0.0, spacing=0):

    # Background
    add Solid(gui.game_background_color)

    # Left navigation panel
    add Solid(gui.game_nav_background):

        xpos 0
        ypos 0

        xsize gui.game_nav_width
        ysize config.screen_height

    # Panel border
    add Solid(gui.game_menu_border_color):

        xpos (gui.game_nav_width - gui.game_menu_border)
        ypos 0

        xsize gui.game_menu_border
        ysize config.screen_height

    # Game title
    hbox:

        xpos gui.game_nav_padding
        ypos 70

        spacing 24

        add Solid(gui.game_menu_accent):

            xsize 4
            ysize 70

            yalign 0.5

        text config.name:

            font gui.name_text_font
            size 38
            bold True

            color gui.game_menu_text_color
            yalign 0.5

    # Navigation
    use navigation

    # Return button
    textbutton "Return":

        xpos gui.game_nav_padding
        yalign 1.0
        yoffset -30

        xsize (
            gui.game_nav_width
            - gui.game_nav_padding * 2
        )

        ysize gui.game_nav_button_height

        background Solid(gui.game_nav_button_background)
        hover_background Solid(gui.game_nav_button_hover)

        text_size gui.game_nav_text_size
        text_color gui.game_menu_accent
        text_xalign 0.5
        text_yalign 0.5

        action Return()

    # Page title
    text title:

        xpos (
            gui.game_nav_width
            + gui.game_content_padding
        )

        ypos 64

        font gui.name_text_font
        size gui.game_menu_title_size
        color gui.game_menu_text_color

        bold True

    # Separator
    add Solid(gui.game_menu_border_color):

        xpos (
            gui.game_nav_width
            + gui.game_content_padding
        )

        ypos 160

        xsize (
            config.screen_width
            - gui.game_nav_width
            - gui.game_content_padding * 2
        )

        ysize 2

    # Content area
    frame:

        xpos (
            gui.game_nav_width
            + gui.game_content_padding
        )

        ypos 200

        xsize (
            config.screen_width
            - gui.game_nav_width
            - gui.game_content_padding * 2
        )

        ysize (config.screen_height - 250)

        background None
        padding (0, 0)

        if scroll == "viewport":

            viewport:

                yinitial yinitial
                scrollbars "vertical"
                mousewheel True
                draggable True
                pagekeys True

                vbox:

                    spacing spacing

                    transclude

        elif scroll == "vpgrid":

            vpgrid:

                cols 1
                yinitial yinitial
                spacing spacing

                scrollbars "vertical"
                mousewheel True
                draggable True
                pagekeys True

                transclude

        else:

            transclude

    if main_menu:

        key "game_menu" action ShowMenu("main_menu")

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")


style game_menu_outer_frame is empty
style game_menu_navigation_frame is empty
style game_menu_content_frame is empty
style game_menu_viewport is gui_viewport
style game_menu_side is gui_side
style game_menu_scrollbar is gui_vscrollbar

style game_menu_label is gui_label
style game_menu_label_text is gui_label_text

style return_button is navigation_button
style return_button_text is navigation_button_text

style game_menu_outer_frame:
    bottom_padding 45
    top_padding 180

    background "gui/overlay/game_menu.png"

style game_menu_navigation_frame:
    xsize 420
    yfill True

style game_menu_content_frame:
    left_margin 60
    right_margin 30
    top_margin 15

style game_menu_viewport:
    xsize 1380

style game_menu_vscrollbar:
    unscrollable gui.unscrollable

style game_menu_side:
    spacing 15

style game_menu_label:
    xpos 75
    ysize 180

style game_menu_label_text:
    size 75
    color gui.accent_color
    yalign 0.5

style return_button:
    xpos gui.navigation_xpos
    yalign 1.0
    yoffset -45


## About screen ################################################################
##
## This screen gives credit and copyright information about the game and Ren'Py.
##
## There's nothing special about this screen, and hence it also serves as an
## example of how to make a custom screen.

screen about():

    tag menu

    ## This use statement includes the game_menu screen inside this one. The
    ## vbox child is then included inside the viewport inside the game_menu
    ## screen.
    use game_menu(_("About"), scroll="viewport"):

        style_prefix "about"

        vbox:

            label "[config.name!t]"
            text _("Version [config.version!t]\n")

            ## gui.about is usually set in options.rpy.
            if gui.about:
                text "[gui.about!t]\n"

            text _("Made with {a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only].\n\n[renpy.license!t]")


style about_label is gui_label
style about_label_text is gui_label_text
style about_text is gui_text

style about_label_text:
    size gui.label_text_size


## Load and Save screens #######################################################
##
## These screens are responsible for letting the player save the game and load
## it again. Since they share nearly everything in common, both are implemented
## in terms of a third screen, file_slots.
##
## https://www.renpy.org/doc/html/screen_special.html#save https://
## www.renpy.org/doc/html/screen_special.html#load

screen save():

    tag menu

    use file_slots(_("Save"))


screen load():

    tag menu

    use file_slots(_("Load"))


screen file_slots(title):

    default page_name_value = FilePageNameInputValue(pattern=_("Page {}"), auto=_("Automatic saves"), quick=_("Quick saves"))

    use game_menu(title):

        fixed:

            ## This ensures the input will get the enter event before any of the
            ## buttons do.
            order_reverse True

            ## The page name, which can be edited by clicking on a button.
            button:
                style "page_label"

                key_events True
                xalign 0.5
                action page_name_value.Toggle()

                input:
                    style "page_label_text"
                    value page_name_value

            ## The grid of file slots.
            grid gui.file_slot_cols gui.file_slot_rows:
                style_prefix "slot"

                xalign 0.5
                yalign 0.5

                spacing gui.slot_spacing

                for i in range(gui.file_slot_cols * gui.file_slot_rows):

                    $ slot = i + 1

                    button:

                        action FileAction(slot)

                        xysize (
                            gui.slot_button_width,
                            gui.slot_button_height
                        )

                        background Solid(gui.slot_border_color)
                        hover_background Solid(gui.slot_hover_border_color)

                        padding (
                            gui.slot_border,
                            gui.slot_border
                        )

                        frame:

                            xysize (
                                gui.slot_button_width - 2 * gui.slot_border,
                                gui.slot_button_height - 2 * gui.slot_border
                            )

                            background Solid(gui.slot_background)

                            padding (
                                gui.slot_padding,
                                gui.slot_padding
                            )

                            fixed:

                                xfill True
                                yfill True

                                # Preview area
                                if FileLoadable(slot):

                                    add FileScreenshot(slot):
                                        xpos 0.5
                                        xanchor 0.5
                                        ypos 0

                                        xysize (
                                            config.thumbnail_width,
                                            config.thumbnail_height
                                        )

                                else:

                                    frame:
                                        xpos 0.5
                                        xanchor 0.5
                                        ypos 0

                                        xysize (
                                            config.thumbnail_width,
                                            config.thumbnail_height
                                        )

                                        background Solid(gui.bg_panel_2)
                                        padding (0, 0)

                                        text "+":
                                            xalign 0.5
                                            yalign 0.5
                                            size 40
                                            color gui.line_light

                                # Slot number
                                text "SLOT {:02d}".format(slot):

                                    xpos 0
                                    ypos (config.thumbnail_height + 18)

                                    font gui.technical_font
                                    size 18
                                    color gui.accent_color

                                # Save date / empty text
                                text FileTime(
                                    slot,
                                    format="%d.%m.%Y - %H:%M",
                                    empty=_("Empty slot")
                                ):

                                    xpos 0
                                    ypos (config.thumbnail_height + 56)

                                    font gui.interface_text_font
                                    size gui.slot_button_text_size
                                    color gui.text_secondary

                        key "save_delete" action FileDelete(slot)

            ## Buttons to access other pages.
            vbox:
                style_prefix "page"

                xalign 0.5
                yalign 1.0
                yoffset 0

                hbox:
                    xalign 0.5

                    spacing gui.page_spacing

                    textbutton _("<") action FilePagePrevious()
                    key "save_page_prev" action FilePagePrevious()

                    if config.has_autosave:
                        textbutton _("{#auto_page}A") action FilePage("auto")

                    if config.has_quicksave:
                        textbutton _("{#quick_page}Q") action FilePage("quick")

                    ## range(1, 10) gives the numbers from 1 to 9.
                    for page in range(1, 10):
                        textbutton "[page]" action FilePage(page)

                    textbutton _(">") action FilePageNext()
                    key "save_page_next" action FilePageNext()

                if config.has_sync:

                    null height gui.sync_button_spacing

                    if CurrentScreenName() == "save":

                        textbutton _("Upload Sync"):

                            action UploadSync()
                            xalign 0.5

                            xsize gui.sync_button_width
                            ysize gui.sync_button_height

                            text_size gui.sync_button_text_size

                    else:

                        textbutton _("Download Sync"):

                            action DownloadSync()
                            xalign 0.5

                            xsize gui.sync_button_width
                            ysize gui.sync_button_height

                            text_size gui.sync_button_text_size


style page_label is gui_label
style page_label_text is gui_label_text
style page_button is gui_button
style page_button_text is gui_button_text

style slot_button is gui_button
style slot_button_text is gui_button_text
style slot_time_text is slot_button_text
style slot_name_text is slot_button_text

style page_label:
    xpadding 75
    ypadding 5
    xalign 0.5

style page_label_text:
    textalign 0.5
    layout "subtitle"
    hover_color gui.hover_color

style page_button:

    xsize gui.save_page_button_width
    ysize gui.save_page_button_height

    background Solid(gui.save_page_background)
    hover_background Solid(gui.save_page_hover)
    selected_background Solid(gui.save_page_selected)

    padding (0, 0)


style page_button_text:

    font gui.interface_text_font
    size gui.save_page_button_text_size

    color gui.text_secondary
    hover_color gui.accent_color
    selected_color gui.text_primary

    xalign 0.5
    yalign 0.5

style slot_button:
    properties gui.button_properties("slot_button")

style slot_button_text:
    properties gui.text_properties("slot_button")


## Preferences screen ##########################################################
##
## The preferences screen allows the player to configure the game to better suit
## themselves.
##
## https://www.renpy.org/doc/html/screen_special.html#preferences

screen preferences():

    tag menu

    use game_menu(_("Preferences"), scroll="viewport"):

        vbox:

            hbox:
                box_wrap True
                spacing gui.settings_group_spacing

                if renpy.variant("pc") or renpy.variant("web"):

                    vbox:
                        style_prefix "radio"
                        xsize gui.settings_slider_group_width

                        label _("Display")
                        textbutton _("Window") action Preference("display", "window")
                        textbutton _("Fullscreen") action Preference("display", "fullscreen")

                vbox:
                    style_prefix "check"
                    xsize gui.settings_slider_group_width

                    label _("Skip")
                    textbutton _("Unseen Text") action Preference("skip", "toggle")
                    textbutton _("After Choices") action Preference("after choices", "toggle")
                    textbutton _("Transitions") action InvertSelected(Preference("transitions", "toggle"))

                ## Additional vboxes of type "radio_pref" or "check_pref" can be
                ## added here, to add additional creator-defined preferences.

            null height gui.settings_section_spacing

            hbox:
                style_prefix "slider"
                box_wrap True
                spacing gui.settings_group_spacing

                vbox:

                    text _("Dialogue"):
                        style "pref_label_text"

                    label _("Text Speed")
                    bar value Preference("text speed")

                    label _("Auto-Forward Time")
                    bar value Preference("auto-forward time")

                vbox:

                    text _("Audio"):
                        style "pref_label_text"

                    if config.has_music:
                        label _("Music Volume")

                        hbox:
                            bar value Preference("music volume")

                    if config.has_sound:

                        label _("Sound Volume")

                        hbox:
                            bar value Preference("sound volume")

                            if config.sample_sound:
                                textbutton _("Test") action Play("sound", config.sample_sound)

                    


                    if config.has_voice:
                        label _("Voice Volume")

                        hbox:
                            bar value Preference("voice volume")

                            if config.sample_voice:
                                textbutton _("Test") action Play("voice", config.sample_voice)

                    if config.has_music or config.has_sound or config.has_voice:
                        null height gui.pref_spacing

                        textbutton _("Mute All"):
                            action Preference("all mute", "toggle")
                            style "mute_all_button"


style pref_label is gui_label
style pref_label_text is gui_label_text
style pref_vbox is vbox

style radio_label is pref_label
style radio_label_text is pref_label_text
style radio_button is gui_button
style radio_button_text is gui_button_text
style radio_vbox is pref_vbox

style check_label is pref_label
style check_label_text is pref_label_text
style check_button is gui_button
style check_button_text is gui_button_text
style check_vbox is pref_vbox

style slider_label is pref_label
style slider_label_text is pref_label_text
style slider_slider is gui_slider
style slider_button is gui_button
style slider_button_text is gui_button_text
style slider_pref_vbox is pref_vbox

style mute_all_button is check_button
style mute_all_button_text is check_button_text

style pref_label:
    top_margin gui.pref_spacing
    bottom_margin 3

style pref_label_text:

    yalign 1.0

    font gui.name_text_font
    size gui.settings_heading_size
    color gui.settings_heading_color

    bold True

style pref_vbox:
    xsize 338

style slider_label_text:

    font gui.interface_text_font
    size gui.settings_text_size

    color gui.settings_text_color
    bold False

style radio_vbox:
    spacing gui.settings_item_spacing

style radio_button:

    properties gui.button_properties("radio_button")

    background None

    left_padding (
        gui.settings_icon_left
        + gui.settings_icon_size
        + gui.settings_icon_spacing
    )

    foreground Transform(
        "gui/button/radio_idle.svg",
        matrixcolor=TintMatrix(gui.settings_icon_idle),
        xysize=(gui.settings_icon_size, gui.settings_icon_size),
        xpos=gui.settings_icon_left,
        yalign=0.5
    )

    hover_foreground Transform(
        "gui/button/radio_idle.svg",
        matrixcolor=TintMatrix(gui.settings_icon_hover),
        xysize=(gui.settings_icon_size, gui.settings_icon_size),
        xpos=gui.settings_icon_left,
        yalign=0.5
    )

    selected_foreground Transform(
        "gui/button/radio_selected.svg",
        matrixcolor=TintMatrix(gui.settings_icon_selected),
        xysize=(gui.settings_icon_size, gui.settings_icon_size),
        xpos=gui.settings_icon_left,
        yalign=0.5
    )

style radio_button_text:
    font gui.interface_text_font
    size gui.settings_text_size

    color gui.settings_text_color
    hover_color gui.settings_icon_hover

    selected_color gui.settings_text_color
    selected_hover_color gui.settings_icon_hover

style check_vbox:
    spacing gui.settings_item_spacing

style check_button:

    properties gui.button_properties("check_button")

    background None

    left_padding (
        gui.settings_icon_left
        + gui.settings_icon_size
        + gui.settings_icon_spacing
    )

    idle_foreground Transform(
        "gui/button/check_idle.svg",
        matrixcolor=TintMatrix(gui.settings_icon_idle),
        xysize=(gui.settings_icon_size, gui.settings_icon_size),
        xpos=gui.settings_icon_left,
        yalign=0.5
    )

    hover_foreground Transform(
        "gui/button/check_idle.svg",
        matrixcolor=TintMatrix(gui.settings_icon_hover),
        xysize=(gui.settings_icon_size, gui.settings_icon_size),
        xpos=gui.settings_icon_left,
        yalign=0.5
    )

    selected_foreground Transform(
        "gui/button/check_selected.svg",
        matrixcolor=TintMatrix(gui.settings_icon_selected),
        xysize=(gui.settings_icon_size, gui.settings_icon_size),
        xpos=gui.settings_icon_left,
        yalign=0.5
    )

style check_button_text:
    font gui.interface_text_font
    size gui.settings_text_size

    color gui.settings_text_color
    hover_color gui.settings_icon_hover

    selected_color gui.settings_text_color
    selected_hover_color gui.settings_icon_hover

style slider_slider:

    xsize gui.settings_slider_width
    ysize gui.settings_slider_height

    left_bar Solid(gui.settings_slider_fill)
    right_bar Solid(gui.settings_slider_empty)

    hover_left_bar Solid(gui.settings_slider_hover)
    hover_right_bar Solid(gui.settings_slider_empty)

    thumb Transform(
        Solid(gui.settings_slider_thumb),
        xysize=(
            gui.settings_thumb_width,
            gui.settings_slider_height
        )
    )

    thumb_shadow None

    left_gutter 0
    right_gutter 0

    bar_resizing True

style slider_button:
    properties gui.button_properties("slider_button")
    yalign 0.5
    left_margin 15

style slider_button_text:
    properties gui.text_properties("slider_button")

style slider_vbox:

    xsize gui.settings_slider_group_width
    spacing gui.settings_item_spacing


## History screen ##############################################################
##
## This is a screen that displays the dialogue history to the player. While
## there isn't anything special about this screen, it does have to access the
## dialogue history stored in _history_list.
##
## https://www.renpy.org/doc/html/history.html


screen history():

    tag menu
    predict False

    use game_menu(_("History"), scroll="viewport", yinitial=1.0, spacing=gui.history_spacing):

        for h in _history_list:

            frame:

                xfill True

                background Solid(gui.history_border_color)

                padding (
                    gui.history_panel_border,
                    gui.history_panel_border
                )

                frame:

                    xfill True

                    background Solid(gui.history_panel_color)

                    padding (
                        gui.history_panel_padding,
                        gui.history_panel_padding
                    )

                    vbox:

                        spacing gui.history_content_spacing

                        # Character name
                        if h.who:

                            hbox:

                                spacing gui.history_accent_spacing

                                add Solid(gui.history_name_color):

                                    xsize gui.history_accent_width
                                    ysize gui.history_accent_height

                                    yalign 0.5

                                text h.who:

                                    substitute False

                                    font gui.name_text_font
                                    size gui.history_name_size

                                    color gui.history_name_color

                                    bold True
                                    yalign 0.5

                        # Dialogue
                        $ what = renpy.filter_text_tags(
                            h.what,
                            allow=gui.history_allow_tags
                        )

                        text what:

                            substitute False

                            font gui.text_font
                            size gui.history_dialogue_size

                            color gui.history_dialogue_color

        # Empty history
        if not _history_list:

            text _("The dialogue history is empty."):

                font gui.interface_text_font
                size gui.history_dialogue_size
                color gui.text_secondary



## This determines what tags are allowed to be displayed on the history screen.

define gui.history_allow_tags = { "alt", "noalt", "rt", "rb", "art" }


style history_window is empty

style history_name is gui_label
style history_name_text is gui_label_text
style history_text is gui_text

style history_label is gui_label
style history_label_text is gui_label_text

style history_window:
    xfill True
    ysize gui.history_height

style history_name:
    xpos gui.history_name_xpos
    xanchor gui.history_name_xalign
    ypos gui.history_name_ypos
    xsize gui.history_name_width

style history_name_text:
    min_width gui.history_name_width
    textalign gui.history_name_xalign

style history_text:
    xpos gui.history_text_xpos
    ypos gui.history_text_ypos
    xanchor gui.history_text_xalign
    xsize gui.history_text_width
    min_width gui.history_text_width
    textalign gui.history_text_xalign
    layout ("subtitle" if gui.history_text_xalign else "tex")

style history_label:
    xfill True

style history_label_text:
    xalign 0.5


## Help screen #################################################################
##
## A screen that gives information about key and mouse bindings. It uses other
## screens (keyboard_help, mouse_help, and gamepad_help) to display the actual
## help.

screen help():

    tag menu

    default device = "keyboard"

    use game_menu(_("Help"), scroll="viewport"):

        style_prefix "help"

        vbox:
            spacing 23

            hbox:

                textbutton _("Keyboard") action SetScreenVariable("device", "keyboard")
                textbutton _("Mouse") action SetScreenVariable("device", "mouse")

                if GamepadExists():
                    textbutton _("Gamepad") action SetScreenVariable("device", "gamepad")

            if device == "keyboard":
                use keyboard_help
            elif device == "mouse":
                use mouse_help
            elif device == "gamepad":
                use gamepad_help


screen keyboard_help():

    hbox:
        label _("Enter")
        text _("Advances dialogue and activates the interface.")

    hbox:
        label _("Space")
        text _("Advances dialogue without selecting choices.")

    hbox:
        label _("Arrow Keys")
        text _("Navigate the interface.")

    hbox:
        label _("Escape")
        text _("Accesses the game menu.")

    hbox:
        label _("Ctrl")
        text _("Skips dialogue while held down.")

    hbox:
        label _("Tab")
        text _("Toggles dialogue skipping.")

    hbox:
        label _("Page Up")
        text _("Rolls back to earlier dialogue.")

    hbox:
        label _("Page Down")
        text _("Rolls forward to later dialogue.")

    hbox:
        label "H"
        text _("Hides the user interface.")

    hbox:
        label "S"
        text _("Takes a screenshot.")

    hbox:
        label "V"
        text _("Toggles assistive {a=https://www.renpy.org/l/voicing}self-voicing{/a}.")

    hbox:
        label "Shift+A"
        text _("Opens the accessibility menu.")


screen mouse_help():

    hbox:
        label _("Left Click")
        text _("Advances dialogue and activates the interface.")

    hbox:
        label _("Middle Click")
        text _("Hides the user interface.")

    hbox:
        label _("Right Click")
        text _("Accesses the game menu.")

    hbox:
        label _("Mouse Wheel Up")
        text _("Rolls back to earlier dialogue.")

    hbox:
        label _("Mouse Wheel Down")
        text _("Rolls forward to later dialogue.")


screen gamepad_help():

    hbox:
        label _("Right Trigger\nA/Bottom Button")
        text _("Advances dialogue and activates the interface.")

    hbox:
        label _("Left Trigger\nLeft Shoulder")
        text _("Rolls back to earlier dialogue.")

    hbox:
        label _("Right Shoulder")
        text _("Rolls forward to later dialogue.")

    hbox:
        label _("D-Pad, Sticks")
        text _("Navigate the interface.")

    hbox:
        label _("Start, Guide, B/Right Button")
        text _("Accesses the game menu.")

    hbox:
        label _("Y/Top Button")
        text _("Hides the user interface.")

    textbutton _("Calibrate") action GamepadCalibrate()


style help_button is gui_button
style help_button_text is gui_button_text
style help_label is gui_label
style help_label_text is gui_label_text
style help_text is gui_text

style help_button:
    properties gui.button_properties("help_button")
    xmargin 12

style help_button_text:
    properties gui.text_properties("help_button")

style help_label:
    xsize 375
    right_padding 30

style help_label_text:
    size gui.text_size
    xalign 1.0
    textalign 1.0



################################################################################
## Additional screens
################################################################################


## Confirm screen ##############################################################
##
## The confirm screen is called when Ren'Py wants to ask the player a yes or no
## question.
##
## https://www.renpy.org/doc/html/screen_special.html#confirm


screen confirm(message, yes_action, no_action):

    modal True
    zorder 200

    style_prefix "confirm"

    # Dark overlay
    add Solid(gui.confirm_overlay)

    # Confirmation panel
    frame:

        vbox:

            xfill True
            spacing gui.confirm_content_spacing

            # Title
            hbox:

                spacing 16

                add Solid(gui.confirm_title_color):

                    xsize 4
                    ysize gui.confirm_title_size
                    yalign 0.5

                text _("Confirmation"):

                    font gui.name_text_font
                    size gui.confirm_title_size
                    color gui.confirm_title_color

                    bold True
                    yalign 0.5

            # Separator
            add Solid(gui.confirm_panel_border_color):

                xsize (
                    gui.confirm_panel_width
                    - 2 * gui.confirm_panel_padding
                )

                ysize 2

            # Confirmation message
            label _(message):

                style "confirm_prompt"
                xalign 0.5

            # Buttons
            hbox:

                xalign 0.5
                spacing gui.confirm_action_spacing

                textbutton _("Yes"):
                    action yes_action

                textbutton _("No"):
                    action no_action

    # Escape and right-click cancel
    key "game_menu" action no_action



style confirm_frame is gui_frame
style confirm_prompt is gui_prompt
style confirm_prompt_text is gui_prompt_text
style confirm_button is gui_medium_button
style confirm_button_text is gui_medium_button_text


style confirm_frame:

    xsize gui.confirm_panel_width

    xalign 0.5
    yalign 0.5

    background Frame(
        Composite(
            (20, 20),
            (0, 0), Solid(gui.confirm_panel_border_color),
            (gui.confirm_panel_border, gui.confirm_panel_border),
            Solid(
                gui.confirm_panel_background,
                xsize=20 - 2 * gui.confirm_panel_border,
                ysize=20 - 2 * gui.confirm_panel_border
            )
        ),
        gui.confirm_panel_border,
        gui.confirm_panel_border
    )

    padding (
        gui.confirm_panel_padding,
        gui.confirm_panel_padding
    )


style confirm_prompt_text:

    font gui.interface_text_font
    size gui.confirm_message_size
    color gui.confirm_message_color

    textalign 0.5
    layout "subtitle"


style confirm_button:

    xysize (
        gui.confirm_action_width,
        gui.confirm_action_height
    )

    background Solid(gui.confirm_action_background)
    hover_background Solid(gui.confirm_action_hover)

    padding (0, 0)


style confirm_button_text:

    font gui.interface_text_font
    size gui.confirm_action_text_size

    color gui.confirm_action_text_color
    hover_color gui.confirm_action_text_color

    xalign 0.5
    yalign 0.5



## Skip indicator screen #######################################################
##
## The skip_indicator screen is displayed to indicate that skipping is in
## progress.
##
## https://www.renpy.org/doc/html/screen_special.html#skip-indicator

screen skip_indicator():

    zorder 100
    style_prefix "skip"

    frame:

        hbox:
            spacing 9

            text _("Skipping")

            text "▸" at delayed_blink(0.0, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.2, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.4, 1.0) style "skip_triangle"


## This transform is used to blink the arrows one after another.
transform delayed_blink(delay, cycle):
    alpha .5

    pause delay

    block:
        linear .2 alpha 1.0
        pause .2
        linear .2 alpha 0.5
        pause (cycle - .4)
        repeat


style skip_frame is empty
style skip_text is gui_text
style skip_triangle is skip_text

style skip_frame:
    ypos gui.skip_ypos
    background Frame("gui/skip.png", gui.skip_frame_borders, tile=gui.frame_tile)
    padding gui.skip_frame_borders.padding

style skip_text:
    size gui.notify_text_size

style skip_triangle:
    ## We have to use a font that has the BLACK RIGHT-POINTING SMALL TRIANGLE
    ## glyph in it.
    font "DejaVuSans.ttf"


## Notify screen ###############################################################
##
## The notify screen is used to show the player a message. (For example, when
## the game is quicksaved or a screenshot has been taken.)
##
## https://www.renpy.org/doc/html/screen_special.html#notify-screen

screen notify(message):

    zorder 100
    style_prefix "notify"

    frame at notify_appear:
        text "[message!tq]"

    timer 3.25 action Hide('notify')


transform notify_appear:
    on show:
        alpha 0
        linear .25 alpha 1.0
    on hide:
        linear .5 alpha 0.0


style notify_frame is empty
style notify_text is gui_text

style notify_frame:
    ypos gui.notify_ypos

    background Frame("gui/notify.png", gui.notify_frame_borders, tile=gui.frame_tile)
    padding gui.notify_frame_borders.padding

style notify_text:
    properties gui.text_properties("notify")


## NVL screen ##################################################################
##
## This screen is used for NVL-mode dialogue and menus.
##
## https://www.renpy.org/doc/html/screen_special.html#nvl


screen nvl(dialogue, items=None):

    window:
        style "nvl_window"

        has vbox:
            spacing gui.nvl_spacing

        ## Displays dialogue in either a vpgrid or the vbox.
        if gui.nvl_height:

            vpgrid:
                cols 1
                yinitial 1.0

                use nvl_dialogue(dialogue)

        else:

            use nvl_dialogue(dialogue)

        ## Displays the menu, if given. The menu may be displayed incorrectly if
        ## config.narrator_menu is set to True.
        for i in items:

            textbutton i.caption:
                action i.action
                style "nvl_button"

    add SideImage() xalign 0.0 yalign 1.0


screen nvl_dialogue(dialogue):

    for d in dialogue:

        window:
            id d.window_id

            fixed:
                yfit gui.nvl_height is None

                if d.who is not None:

                    text d.who:
                        id d.who_id

                text d.what:
                    id d.what_id


## This controls the maximum number of NVL-mode entries that can be displayed at
## once.
define config.nvl_list_length = gui.nvl_list_length

style nvl_window is default
style nvl_entry is default

style nvl_label is say_label
style nvl_dialogue is say_dialogue

style nvl_button is button
style nvl_button_text is button_text

style nvl_window:
    xfill True
    yfill True

    background "gui/nvl.png"
    padding gui.nvl_borders.padding

style nvl_entry:
    xfill True
    ysize gui.nvl_height

style nvl_label:
    xpos gui.nvl_name_xpos
    xanchor gui.nvl_name_xalign
    ypos gui.nvl_name_ypos
    yanchor 0.0
    xsize gui.nvl_name_width
    min_width gui.nvl_name_width
    textalign gui.nvl_name_xalign

style nvl_dialogue:
    xpos gui.nvl_text_xpos
    xanchor gui.nvl_text_xalign
    ypos gui.nvl_text_ypos
    xsize gui.nvl_text_width
    min_width gui.nvl_text_width
    textalign gui.nvl_text_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_thought:
    xpos gui.nvl_thought_xpos
    xanchor gui.nvl_thought_xalign
    ypos gui.nvl_thought_ypos
    xsize gui.nvl_thought_width
    min_width gui.nvl_thought_width
    textalign gui.nvl_thought_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_button:
    properties gui.button_properties("nvl_button")
    xpos gui.nvl_button_xpos
    xanchor gui.nvl_button_xalign

style nvl_button_text:
    properties gui.text_properties("nvl_button")


## Bubble screen ###############################################################
##
## The bubble screen is used to display dialogue to the player when using speech
## bubbles. The bubble screen takes the same parameters as the say screen, must
## create a displayable with the id of "what", and can create displayables with
## the "namebox", "who", and "window" ids.
##
## https://www.renpy.org/doc/html/bubble.html#bubble-screen

screen bubble(who, what):
    style_prefix "bubble"

    window:
        id "window"

        if who is not None:

            window:
                id "namebox"
                style "bubble_namebox"

                text who:
                    id "who"

        text what:
            id "what"

        default ctc = None
        showif ctc:
            add ctc

style bubble_window is empty
style bubble_namebox is empty
style bubble_who is default
style bubble_what is default

style bubble_window:
    xpadding 30
    top_padding 5
    bottom_padding 5

style bubble_namebox:
    xalign 0.5

style bubble_who:
    xalign 0.5
    textalign 0.5
    color "#000"

style bubble_what:
    align (0.5, 0.5)
    text_align 0.5
    layout "subtitle"
    color "#000"

define bubble.frame = Frame("gui/bubble.png", 55, 55, 55, 95)
define bubble.thoughtframe = Frame("gui/thoughtbubble.png", 55, 55, 55, 55)

define bubble.properties = {
    "bottom_left" : {
        "window_background" : Transform(bubble.frame, xzoom=1, yzoom=1),
        "window_bottom_padding" : 27,
    },

    "bottom_right" : {
        "window_background" : Transform(bubble.frame, xzoom=-1, yzoom=1),
        "window_bottom_padding" : 27,
    },

    "top_left" : {
        "window_background" : Transform(bubble.frame, xzoom=1, yzoom=-1),
        "window_top_padding" : 27,
    },

    "top_right" : {
        "window_background" : Transform(bubble.frame, xzoom=-1, yzoom=-1),
        "window_top_padding" : 27,
    },

    "thought" : {
        "window_background" : bubble.thoughtframe,
    }
}

define bubble.expand_area = {
    "bottom_left" : (0, 0, 0, 22),
    "bottom_right" : (0, 0, 0, 22),
    "top_left" : (0, 22, 0, 0),
    "top_right" : (0, 22, 0, 0),
    "thought" : (0, 0, 0, 0),
}



################################################################################
## Mobile Variants
################################################################################

style pref_vbox:
    variant "medium"
    xsize 675

## Since a mouse may not be present, we replace the quick menu with a version
## that uses fewer and bigger buttons that are easier to touch.
screen quick_menu():
    variant "touch"

    zorder 100

    if quick_menu:

        hbox:
            style "quick_menu"
            style_prefix "quick"

            textbutton _("Back") action Rollback()
            textbutton _("Skip") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("Auto") action Preference("auto-forward", "toggle")
            textbutton _("Menu") action ShowMenu()


style window:
    variant "small"
    background "gui/phone/textbox.png"

style radio_button:
    variant "small"
    foreground "gui/phone/button/radio_[prefix_]foreground.png"

style check_button:
    variant "small"
    foreground "gui/phone/button/check_[prefix_]foreground.png"

style nvl_window:
    variant "small"
    background "gui/phone/nvl.png"

style main_menu_frame:
    variant "small"
    background "gui/phone/overlay/main_menu.png"

style game_menu_outer_frame:
    variant "small"
    background "gui/phone/overlay/game_menu.png"

style game_menu_navigation_frame:
    variant "small"
    xsize 510

style game_menu_content_frame:
    variant "small"
    top_margin 0

style game_menu_viewport:
    variant "small"
    xsize 1305

style pref_vbox:
    variant "small"
    xsize 600

style bar:
    variant "small"
    ysize gui.bar_size
    left_bar Frame("gui/phone/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/phone/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    variant "small"
    xsize gui.bar_size
    top_bar Frame("gui/phone/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/phone/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    variant "small"

    ysize gui.scrollbar_mobile_size

    base_bar Solid(gui.scrollbar_background)
    thumb Solid(gui.scrollbar_thumb_color)
    hover_thumb Solid(gui.scrollbar_hover_color)

    thumb_shadow None

    left_gutter 0
    right_gutter 0

    unscrollable "hide"


style vscrollbar:
    variant "small"

    xsize gui.scrollbar_mobile_size

    base_bar Solid(gui.scrollbar_background)
    thumb Solid(gui.scrollbar_thumb_color)
    hover_thumb Solid(gui.scrollbar_hover_color)

    thumb_shadow None

    top_gutter 0
    bottom_gutter 0

    unscrollable "hide"

style slider:
    variant "small"
    ysize gui.slider_size
    base_bar Frame("gui/phone/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/phone/slider/horizontal_[prefix_]thumb.png"

style vslider:
    variant "small"
    xsize gui.slider_size
    base_bar Frame("gui/phone/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/phone/slider/vertical_[prefix_]thumb.png"

style slider_vbox:
    variant "small"
    xsize None

style slider_slider:
    variant "small"
    xsize 900


screen suspicion_bar():

    zorder 90

    # Suspicion status and color
    if suspicion < 30:
        $ status = "STABLE"
        $ bar_color = gui.suspicion_low

    elif suspicion < 70:
        $ status = "ELEVATED"
        $ bar_color = gui.suspicion_mid

    elif suspicion < 90:
        $ status = "HIGH"
        $ bar_color = gui.suspicion_high

    else:
        $ status = "CRITICAL"
        $ bar_color = gui.suspicion_glow

    if not gui.suspicion_dynamic_color:
        $ bar_color = gui.suspicion_high

    frame:

        xpos gui.suspicion_xpos
        yalign gui.suspicion_yalign

        xysize (
            gui.suspicion_panel_width,
            gui.suspicion_panel_height
        )

        background Solid(gui.suspicion_border_color)

        padding (
            gui.suspicion_panel_border,
            gui.suspicion_panel_border
        )

        frame:

            xfill True
            yfill True

            background Solid(gui.suspicion_background)
            padding (0, 0)

            fixed:

                # Title
                text "SUSPICION":

                    xalign 0.5
                    ypos 18

                    font gui.technical_font
                    size gui.suspicion_label_size
                    color gui.suspicion_text_color

                # Separator
                add Solid(gui.line_dark):

                    xpos 20
                    ypos 52

                    xsize (gui.suspicion_panel_width - 40 - gui.suspicion_panel_border * 2)

                    ysize 2

                # Vertical suspicion bar
                vbar:

                    xpos gui.suspicion_bar_xpos
                    ypos gui.suspicion_bar_ypos

                    xsize gui.suspicion_bar_width
                    ysize gui.suspicion_bar_height

                    value AnimatedValue(
                        suspicion,
                        100,
                        delay=gui.suspicion_animation_speed
                    )

                    top_bar Solid(gui.suspicion_empty)
                    bottom_bar Solid(bar_color)

                    thumb None
                    thumb_shadow None

                    bar_invert False
                    top_gutter 0
                    bottom_gutter 0

                # Measurement ticks
                for mark in range(
                    0, 101, gui.suspicion_tick_spacing
                ):

                    add Solid(gui.suspicion_scale_color):

                        xpos (gui.suspicion_bar_xpos + gui.suspicion_bar_width + 12)

                        ypos int(
                            gui.suspicion_bar_ypos
                            + gui.suspicion_bar_height
                            * (100 - mark) / 100.0
                        )

                        xsize (
                            gui.suspicion_tick_major_width
                            if mark % 25 == 0
                            else gui.suspicion_tick_width
                        )

                        ysize gui.suspicion_tick_thickness

                # Scale numbers
                for mark in [0, 25, 50, 75, 100]:

                    text str(mark):

                        xpos (gui.suspicion_bar_xpos + gui.suspicion_bar_width + 22 + gui.suspicion_tick_major_width)

                        ypos int(
                            gui.suspicion_bar_ypos
                            + gui.suspicion_bar_height
                            * (100 - mark) / 100.0
                        )

                        yanchor 0.5

                        font gui.technical_font
                        size gui.suspicion_scale_size
                        color gui.suspicion_text_color

                # Percentage
                if gui.suspicion_show_percentage:

                    text "[suspicion]%":

                        xalign 0.5

                        ypos (
                            gui.suspicion_bar_ypos
                            + gui.suspicion_bar_height
                            + 24
                        )

                        font gui.technical_font
                        size gui.suspicion_value_size
                        color gui.suspicion_high

                # Status
                if gui.suspicion_show_status:

                    text status:

                        xalign 0.5
                        yalign 1.0
                        yoffset -18

                        font gui.technical_font
                        size gui.suspicion_status_size
                        color gui.suspicion_text_color

screen scientific_menu():

    tag menu
    modal True

    # Background overlay
    add Solid(gui.system_menu_overlay)

    frame:

        xalign 0.5
        yalign 0.5

        xsize gui.system_menu_width

        background Solid(gui.system_menu_border_color)

        padding (
            gui.system_menu_border,
            gui.system_menu_border
        )

        frame:

            xfill True

            background Solid(gui.system_menu_background)

            padding (
                gui.system_menu_padding,
                gui.system_menu_padding
            )

            vbox:

                spacing gui.system_menu_button_spacing

                # Menu title
                text "Menu":

                    font gui.name_text_font
                    size gui.system_menu_title_size
                    color gui.system_menu_text_color
                    bold True

                # Green separator
                add Solid(gui.system_menu_accent):

                    xsize (
                        gui.system_menu_width
                        - 2 * gui.system_menu_border
                        - 2 * gui.system_menu_padding
                    )

                    ysize 2

                null height 8

                # Menu buttons
                use scientific_menu_button(
                    "Resume", Return()
                )

                use scientific_menu_button(
                    "Save", ShowMenu("save")
                )

                use scientific_menu_button(
                    "Load", ShowMenu("load")
                )

                use scientific_menu_button(
                    "History", ShowMenu("history")
                )

                use scientific_menu_button(
                    "Settings", ShowMenu("preferences")
                )

                use scientific_menu_button(
                    "Main Menu", MainMenu()
                )

                use scientific_menu_button(
                    "Quit", Quit()
                )

    key "game_menu" action Return()

screen scientific_menu_button(label, button_action):

    textbutton label:

        action button_action

        xfill True
        yminimum gui.system_menu_button_height

        background Solid(
            gui.system_menu_button_background
        )

        hover_background Solid(
            gui.system_menu_button_hover
        )

        text_font gui.interface_text_font
        text_size gui.system_menu_text_size

        text_color gui.system_menu_text_color
        text_hover_color gui.system_menu_accent

        text_xalign 0.0
        text_yalign 0.5

        padding (
            gui.system_menu_button_padding,
            10
        )