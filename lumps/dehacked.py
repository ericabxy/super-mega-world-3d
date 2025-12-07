#!/usr/bin/env python
"""DeHackEd lump builder
This is a rough script. Will be polished and modularized later.
"""
from deh9000 import *

# remove some unneeded weapons
weaponinfo[wp_shotgun].clear()
weaponinfo[wp_supershotgun].clear()
weaponinfo[wp_chaingun].clear()
# configure the fist to trigger a jumping action
weaponinfo[wp_fist].clear_states()
with open('jumping.states') as file:
    weaponinfo[wp_fist].update(states.parse(
        file.read()
    ))
# Armor bonus = Golden coin
mobjinfo[MT_MISC2].clear_states()
dehfile.reclaim_states(4)
mobjinfo[MT_MISC2].update(states.parse('''
    Spawn:
        BON2 A 4 Bright
        BON2 B 4 Bright
        BON2 C 4 Bright
        BON2 D 4 Bright
        Loop
'''))
mobjinfo[MT_PLASMA].clear_states()
dehfile.reclaim_states(7)
with open('vilejumper.states') as file:
    mobjinfo[MT_PLASMA].update(states.parse(
        file.read()
    ))
mobjinfo[MT_PLASMA].speed = 0
dehfile.miscdata.initial_health = 2147483647
dehfile.miscdata.initial_bullets = 0
dehfile.miscdata.max_health = 2147483647
dehfile.miscdata.max_soulsphere = 2147483647
dehfile.miscdata.megasphere_health = 2147483647
dehfile.miscdata.soulsphere_health = 0
dehfile.strings.GOTHTHBONUS = 'Gaining health may crash the game!'
dehfile.strings.GOTARMBONUS = 'Got a golden coin!'
dehfile.save('dehacked.lmp')
