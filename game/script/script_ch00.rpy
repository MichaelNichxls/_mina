# TODO: rename to ch00_intro or ch00_main, then ch00_intro_awake
# TODO: nest labels; utilize local labels
# TODO: call from; call expression
label ch00:
    $ persistent.playthrough = 1
    
    scene black
    play music room fadein .5
    pause

    "..."
    
    # TODO: style
    $ persistent.player_name = renpy.input(
        "What's your name...?",
        allow="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz",
        length=12
    ).upper()

    stop music fadeout .5

    "..."
        
    if not persistent.player_name:
        "Oh, right... My name is [m.name]--silly me."
    elif persistent.player_name == "MINA":
        "\"[persistent.player_name]\"?"
        "Silly me, how could I forget my own name?"
    else:
        "\"[persistent.player_name]\"?"
        "LOL, what am I talking about? My name is [m.name]!"
    
    "I had the weirdest dream... like I was the main character of a visual novel."
    "{cps=1}..."
    "... I should probably wake up now, huh...?"
    "{cps=1}..."
    "... God, but I'm {cps=*.25}sooo tireeed{/cps}..."
    "{cps=1}..."
    "... Okay, fine..."

    scene bg ceiling
    play music room fadein .5
    with dissolve

    "I give an obnoxiously loud yawn as I open my eyes--{size=*.75}it's so dry."
    m "Eyedrops..."
    "{cps=1}..."
    m "That's better--was I talking in my sleep?"
    "As I slowly begin to open my eyes, the first challenge of any day is not getting on my phone first thing in the morning."
    "Then again, I have no idea where my phone is... It should be on my nightstand, but--"
    "{cps=1}..."
    m "{i}Anywaaay{/i}, good morning, ceiling!"
    "I always enjoy making out the shapes and constellations on the ceiling."
    "{cps=1}..."
    "I yawn again..."
    "It's best I get out of bed right about now. Today's a special day!"
    
    # TODO: style
    menu:
        "What to do, what to do...?"
        "Five more minutes...":
            jump ch00_end_bedridden
        "Get your lazy ass up, [m.name]!":
            jump ch00_awake

label ch00_awake:
    scene bg room
    play music silly fadeout .5
    with dissolve

    "I got my lazy ass up out of bed, but I'm not happy about it."
    "Wait, wha--? Who made my bed?"
    "... Must've been the gremlin living somewhere in my room..."
    "{cps=1}..."
    "It's best I don't talk about \"it\"."

    $ renpy.music.set_pan(-.9, 0, "sound")
    
    stop music fadeout .5
    play sound door_knock
    scene bg room back
    with Dissolve(.1)

    "...?"
    m "Hello?"
    "{cps=1}..."

    show bg room back:
        align (0, .5)
        zoom 1.5
    with Dissolve(.1)

    m "{i}Hellooo...?"
    "{cps=1}..."

    $ renpy.music.set_pan(0, 0, "sound")
    jump ch00_door

label ch00_room:
    scene bg room
    play music silly fadeout .5 if_changed
    with dissolve

    menu:
        "What to do, what to do...?"
        "Examine bed.":
            jump ch00_bed
        "Examine desk.":
            jump ch00_desk
        "Examine {color=[gui.accent_color]}princess tent{/color}." if mina_stat >= 5:
            jump ch00_tent
        # TODO: get dizzy
        "Turn around.":
            jump ch00_room_back

label ch00_room_back:
    scene bg room back
    play music silly fadeout .5 if_changed
    with dissolve

    menu:
        "What to do, what to do...?"
        "Examine door.":
            jump ch00_door
        "Examine closet.":
            jump ch00_closet
        "Examine {color=[gui.accent_color]}princess tent{/color}." if mina_stat >= 5:
            jump ch00_tent
        # TODO: get dizzy
        "Turn around.":
            jump ch00_room

label ch00_bed:
    scene bg bed
    play music silly fadeout .5 if_changed
    with dissolve

    "My neatly-made bed--{size=*.75}thanks, O gremlin."

    menu:
        "What to do, what to do...?"
        "Examine to-do board." if not seen_todo:
            jump ch00_todo
        "Examine window." if not seen_window:
            jump ch00_window
        "Examine memento wall." if not seen_memento:
            jump ch00_memento
        "Five more minutes in bed, for real...":
            jump ch00_end_bedridden
        "Step back.":
            jump ch00_room

label ch00_todo:
    scene bg todo
    with dissolve

    "My to-do board--{size=*.75}the ink is fossilized..."
    "I've been trying my best to save up for a trip to Japan, but working two jobs can be exhausting."
    "Consistency is also exhausting. I'd honestly rather sink into my bed for the whole day... everyday."
    "Today, however, I think my bed is my worst enemy."
    
    $ mina_stat += 1
    $ seen_todo = True
    jump ch00_bed

label ch00_window:
    scene bg window
    play music outside fadeout .5 fadein 5 volume .5
    with dissolve

    "Sometimes it's nice staring outside the window and listening to the world outside."
    
    window hide
    pause

    window auto
    $ mina_stat += 1
    $ seen_window = True
    jump ch00_bed

label ch00_memento:
    stop music fadeout .5
    scene bg memento
    with dissolve

    "My memento wall--a lot of my life has been cemented onto this wall."
    "It's interesting to think about how different it could look had I met someone different, or maybe not've met someone at all..."
    "It's also a bit sad, seeing that most of these memories can never be relived or reminisced with the same people."
    "But, I'm grateful for the people in my life now--I'm grateful for that gremlin who makes my bed."
    "Even if our time together may be temporary; even if some of these memories are crumpled, torn, or taped back together..."
    "I am who I am today because of every memory on this wall."
    "I am [m.name]! And [m.name] is..."
    "... [m.name]."
    "Just [m.name]."

    menu:
        "Just [m.name]."
        "Just [m.name].":
            pass

    $ renpy.confirm("Just [m.name].")
    $ mina_stat += 3
    $ seen_memento = True

    "{cps=*4}Heehheheehheeheheheheeheehhehhehehheehhehheeeheheheheheheheheheheheheheheheheheheheheeeheheehehheehheheeheheheheheheheheheehehe{nw}"
    "{cps=*4}:3{nw}"

    jump ch00_bed

label ch00_desk:
    scene bg desk
    play music silly fadeout .5 if_changed
    with dissolve

    # TODO: boop :3, do same for mr. nightmare
    "My desk--isn't it cute with all these {outlinecolor=#137a7f}{color=#86cecb}Hatsune Miku{/color}{/outlinecolor} figurines? And posters? And {outlinecolor=#137a7f}{color=#86cecb}Hatsune Miku{/color}{/outlinecolor} figurines? {size=*.75}The gremlin actively helped with it."
    
    # TODO: music box
    menu:
        "What to do, what to do...?"
        "Examine calendar." if not seen_calendar:
            jump ch00_calendar
        "Examine computer." if not seen_computer:
            jump ch00_computer
        "Step back.":
            jump ch00_room

label ch00_calendar:
    scene bg calendar
    with dissolve

    "Today is a special day!"

    scene bg calendar closeup
    with dissolve

    "Today is my birthday!!! I am turning 22 years old!"
    "Not gonna lie, each passing birthday before this one felt like any other day..."
    "But as of recent years, my birthday has started to feel special again--thanks to all of the wonderful friends I've made, {size=*.75}and I guess that gremlin living somewhere in my room."
    "There's just one thing stopping me from celebrating it: that door."

    $ mina_stat += 1
    $ seen_calendar = True
    jump ch00_desk

label ch00_computer:
    scene bg computer
    with dissolve

    "My computer!"

    menu:
        "I wanna play games!":
            "{cps=1}..."
            "I'm too lazy to turn it on."
        "I should start my day.":
            pass
    
    "Best I go and start my day."

    $ mina_stat += 1
    $ seen_computer = True
    jump ch00_desk

label ch00_closet:
    scene bg closet
    play music silly fadeout .5 if_changed
    with dissolve

    "My closet--{size=*.75}I need to clean it out..."

    menu:
        "Examine closet door?" if not seen_closet:
            jump ch00_closet_open
        "Step back.":
            jump ch00_room_back

label ch00_closet_open:
    scene bg closet open
    with dissolve

    "God, there's so many clothes..."
    "I don't have the heart in me to get rid of some, though."
    "I mean, I wear all of them... {size=*.75}I definitely wear all of them..."
    "It's just that they're all me--they all represent a part of who I am."
    "Dressing myself up allows me to express myself in different ways, and if I get rid of even a few, then... I'm limiting myself"
    "{size=*.75}Does that make me a hoarder? Uhhh..."
    "I should put on some clothes now..."

    scene black
    with dissolve

    "{cps=1}..."

    scene bg closet open
    with dissolve

    "Done!"
    "Heheheheheheeehhee..."

    $ mina_stat += 3
    $ seen_closet = True
    jump ch00_closet

label ch00_tent:
    stop music fadeout .5
    scene bg tent
    with dissolve
    pause

    "{cps=1}..."
    
    if seen_tent:
        jump ch00_tent_end

    # TODO: make dynamic; try randomized kerning
    n "Q29tZSBjbG9zZXIuLi4="

    menu:
        "Move closer.":
            pass
        "Turn back.":
            jump ch00_room

    show bg tent:
        align (.5, .6)
        zoom 1.5
    with dissolve

    n "Li4uIENsb3NlciAuLi4="

    menu:
        "Move closer...":
            pass
        "TURN BACK!":
            jump ch00_room

    scene bg tent nightmare
    with dissolve

    n "V2VsY29tZSwgTUlOQS4gSSB3YXMgaG9waW5nIHRvIHNlZSB5b3Ugb24gdGhpcyBzcGVjaWFsIGRheS4="

    menu:
        "I need your advice.":
            pass
        "I should've turned back...":
            n "WW91IGhhdmUgY29tZSB0aGlzIGZhci4gVGhlcmUgaXMgbm8gdHVybmluZyBiYWNrIG5vdy4="
            "You got this, [m.name]..."

    m "I need your advice, [n.name]."
    n "SG93IG1heSBJIGhlbHAgeW91Li4uPw=="
    m "I'm having trouble getting past the door. Today's a special day, after all, and I can't \"celebrate\" it cooped up in my room all day. You understand, right?"
    n "SSB1bmRlcnN0YW5kLi4u"
    n "SW4gb3JkZXIgdG8gbW92ZSBwYXN0IHRoYXQgZG9vciwgeW91IG11c3Qgb3ZlcmNvbWUgeW91ciBncmVhdGVzdCBlbmVteS4="
    n "V2hhdC0tb3IsIHBlcmhhcHMsIHdoby0tZG8geW91IHRoaW5rIHlvdXIgZ3JlYXRlc3QgZW5lbXkgbWlnaHQgYmU/"
    m "My greatest enemy...?"

    menu:
        "My greatest enemy would be..."
        "My bed.":
            n "VGhlIGdyZWF0ZXN0IGVuZW15IGlzIG5vdCB5b3VyIGJlZCwgYnV0LCBpbiBmYWN0LCB5b3Vyc2VsZi4="
        "Myself...":
            n "VGhlIGdyZWF0ZXN0IGVuZW15IGlzLCBpbiBmYWN0LCB5b3Vyc2VsZi4="
            n "SXQgdGFrZXMgYSB0cmVtZW5kb3VzIGFtb3VudCBvZiBjb3VyYWdlIHRvIHJlYWxpemUgdGhhdC4="
    
    window hide
    play sound church_bells volume .5
    $ renpy.pause(9, hard=True)
    $ mina_stat += 5
    $ seen_tent = True

    window auto
    # TODO: not needed
    jump ch00_tent_end

label ch00_tent_end:
    n "SXQgaXMgdGltZSwgTUlOQS4gR28gbm93Lg=="
    m "Thank you, and take care!"
    "I better head back--I feel ready now."

    # TODO: -nightmare?
    scene bg tent -nightmare
    with dissolve
    pause 1
    
    jump ch00_room

label ch00_door:
    stop music fadeout .5
    scene bg door
    with dissolve

    "I have a bad feeling about this..."
    
    menu:
        "Open the door...":
            jump ch00_door_open
        "Maybe I should get ready first.":
            jump ch00_room_back

label ch00_door_open:
    scene bg door knob:
        align (.75, .5)
        linear 10 zoom 1.1
    with dissolve
    
    play sound "<to 6>sfx/scary_swell.ogg"
    play sound "<to 6>sfx/heartbeat.ogg" fadein 6 volume 2
    show black:
        alpha 0
        linear 6 alpha .5
    show vignette:
        alpha 0
        linear 6 alpha 1
    
    $ renpy.pause(6, hard=True)
    
    if not seen_tent or mina_stat < 10:
        scene black
        with Dissolve(.2)

        "Maybe I should get ready first..."
        jump ch00_room_back

    scene bg door
    show white
    with None

    play sound focus
    hide white
    with Dissolve(3)
    
    "I feel ready now."
    
    window hide
    play sound door_unlock
    $ renpy.pause(1, hard=True)

    play sound door_creak
    scene bg door opening
    $ renpy.pause(5, hard=True)
    
    window auto
    jump ch00_end

label ch00_end:
    scene black
    with Dissolve(3)
    play music room fadein .5

    "I stepped outside my room and went downstairs."
    "At the end of my journey laid a homemade strawberry charlotte cake with a jiggly coconut pudding bunny on top."
    "There's a good chunk of the cake missing, as well as a note attached to it..."
    "\"Love, gremlin\", it read."
    "{cps=.75}..."
    "I feel so loved."
    "{b}Good Ending"

    $ persistent.playthrough += 1
    
    if persistent.player_name == "MINA":
        pause 3
        "Happy {size=*.35}late{/size} birthday, [persistent.player_name]! ^w^"

    stop music fadeout 3
    pause 3
    return

label ch00_end_bedridden:
    scene black
    play music room_night fadeout .5 fadein .5
    with dissolve

    "I decided I'd spend just five more minutes in bed."
    "I figured resting my eyes a little longer couldn't hurt, right?"
    "{cps=.75}..."
    "{size=*.75}The crickets outside are relaxing to listen to..."
    "{b}Bad Ending"

    if seen_tent or mina_stat >= 10:
        pause 3
        m "Bro..."
        m "At this point, this is no longer a game about me. The good ending was right in front of you and you chose to go to bed... BRO!."
        m "Honestly, whatever. Go back to the title screen and think about what you've done."
        m "Hmph!..."

    stop music fadeout 3
    pause 3
    return

label ch00_meow:
    scene black
    play music room fadein .5
    pause

    "..."
    # TODO: style
    $ persistent.player_name = renpy.input(
        "Meow...?",
        allow="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz",
        length=12
    ).upper()

    stop music fadeout .5

    "..."
    meow "{cps=*4}MEOW MEOW MEOW MEOW MEOW MEOW MEOW MEOW MEOW MEOW MEOW MEOW MEOW MEOW MEOW MEOW MEOW MEOW MEOW MEOW MEOW MEOW MEOW MEOW MEOW MEOW MEOW MEOW MEOW MEOW MEOW MEOW MEOW MEOW MEOW MEOW{nw}"

    $ persistent.playthrough = 0
    $ renpy.quit()
    return