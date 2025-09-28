# script.rpy

define p = Character("You")
define c = Character("Companion")
define v = Character("Voice")

label start:
    # Play background music
    play music "ambient" fadein 2.0

    # Scene 1 - Forest
    scene bg_forest
    with fade
    p "We’ve come so far… but the gate is still ahead."
    c "Do you feel that? Something’s watching us."

    # Scene 2 - Path
    scene bg_path
    with dissolve
    v "Traveler, your journey ends here."
    v "The gate demands a sacrifice."

    p "A sacrifice...? What do you mean?"

    v "Choose: your life, your companion’s, or your dream itself. Only then may you pass."

    menu:
        "Sacrifice Yourself":
            jump sacrifice_self
        "Sacrifice Companion":
            jump sacrifice_companion
        "Sacrifice Dream":
            jump sacrifice_dream

label sacrifice_self:
    scene bg_ruins
    with fade

    p "If someone must fall… let it be me."
    c "No! Don’t do this—!"
    v "The gate accepts your life."

    stop music fadeout 3.0
    scene black
    with fade

    c "I’ll remember you always…"
    "ENDING 1: Noble Sacrifice"
    return

label sacrifice_companion:
    scene bg_ruins
    with fade

    p "Forgive me, my friend… but I can’t give up my dream."
    c "W-what?! You can’t—"
    v "The gate accepts their life."

    stop music fadeout 3.0
    scene black
    with fade

    p "The dream is mine now… but at what cost?"
    "ENDING 2: Dark Sacrifice"
    return

label sacrifice_dream:
    scene bg_ruins
    with fade

    p "I won’t lose either of us. Take my dream instead."
    v "The gate accepts your dream."
    c "You gave up everything for me… Thank you."

    stop music fadeout 3.0
    scene black
    with fade

    p "We live, but the dream is gone…"
    "ENDING 3: Bittersweet Sacrifice"
    return
