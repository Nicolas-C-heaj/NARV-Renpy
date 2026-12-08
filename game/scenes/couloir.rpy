label couloir:

    scene bg couloir
    with fade

    "You meet Victor in the hallway."

    menu:
        "Smile at Victor":
            $ suspicion = min(100, suspicion + 10)

        "Ignore Victor":
            $ suspicion = max(0, suspicion - 10)

    jump bureau