define build.name = "_mina"
define config.name = _("_mina")
define config.version = "1.0.143"
define config.save_directory = "_mina_143"
define gui.show_name = True
define gui.about = _p("""
Created by Yucchi Games.

Audio assets sourced from:
    {a=https://store.steampowered.com/app/1150690/OMORI/}OMORI{/a},
    {a=https://store.steampowered.com/app/391540/Undertale/}Undertale{/a}, and
    {a=https://store.steampowered.com/app/2134320/ENA_Dream_BBQ/}ENA: Dream BBQ{/a}.
Select code and image assets sourced from:
    {a=https://store.steampowered.com/app/698780/Doki_Doki_Literature_Club/}Doki Doki Literature Club!{/a}.
""" f"""
Happy 22nd birthday, {{color={gui.accent_color}}}Mina{{/color}}!
""")

define config.has_sound = True
define config.has_music = True
define config.has_voice = False
## To allow the user to play a test sound on the sound or voice channel,
## uncomment a line below and use it to set a sample sound to play.
# define config.sample_sound = "sample-sound.ogg"
# define config.sample_voice = "sample-voice.ogg"
# define config.main_menu_music = "main-menu-theme.ogg"
define config.enter_transition = dissolve
define config.exit_transition = dissolve
define config.intra_transition = dissolve
define config.after_load_transition = None
define config.end_game_transition = None
define config.window = "auto"
define config.window_show_transition = Dissolve(.2)
define config.window_hide_transition = Dissolve(.2)
define config.window_icon = "gui/window_icon.png"
# TODO: nearest neighbor only for images and not main menu
define config.nearest_neighbor = True

init python:
    config.replace_text = lambda s: s.replace("--", u"\u2014")

default preferences.text_cps = 30
default preferences.afm_time = 15
default preferences.fullscreen = True

init python:
    build.archive("scripts", "all")
    build.archive("images", "all")
    build.archive("audio", "all")
    build.archive("fonts", "all")

    build.classify("game/**.rpyc", "scripts")
    build.classify("game/**.jpg", "images")
    build.classify("game/**.png", "images")
    build.classify("game/**.wav", "audio")
    build.classify("game/**.mp3", "audio")
    build.classify("game/**.ogg", "audio")
    build.classify("game/**.ttf", "fonts")
    build.classify("game/**.otf", "fonts")
    build.classify("**~", None)
    build.classify("**.rpy", None)
    build.classify("**.bak", None)
    build.classify("**/.**", None)
    build.classify("**/#**", None)
    build.classify("**/thumbs.db", None)
    build.classify("**/cache/", None)

    build.documentation("*.html")
    build.documentation("*.txt")