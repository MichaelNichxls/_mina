label main_menu:
    if persistent.playthrough > 0:
        call screen main_menu
        
    return

label start:
    if persistent.playthrough <= 1:    
        call ch00 from _call_ch00
    elif persistent.playthrough == 2:
        call ch00_meow from _call_ch00_meow
    
    return