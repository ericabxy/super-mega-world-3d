Super Mega World 3D
-------------------

A Boom-compatible 3D platformer proof-of-concept based on assets from OpenGameArt. Instead of weapons, the player can press fire to "leap" a couple feet in the air allowing for jumping challenges.

Requirements/Building
---------------------

Deutex is needed to build. Run Make to compile the "megabros.wad" file.

A Boom-compatible source port like DSDA-Doom or PrBoom+ is needed to play.

Assets Used
-----------

"Mega Bros Tileset" by Davidi Development <https://opengameart.org/content/mega-bros-tileset>. Licensed CC-BY 4.0.

"Fists" player sprites by Scubasteve, from version 0.6.4 of the [Freedoom](https://freedoom.github.io/) project. Used under the [BSD license](https://github.com/freedoom/freedoom/blob/master/COPYING.adoc).

Skyboxes are simple pattern fills I found in GIMP.

"N64 Coins" by n64guy <https://opengameart.org/content/n64-coins>. Licensed CC0.

"Smoke Puff" by Aidan Walker <https://opengameart.org/content/smoke-puff>. Licensed CC0.

"Rainbow Rush" music by Yubatake <https://opengameart.org/content/rainbow-rush>. Licensed CC-BY 4.0. "d_runnin.mid".

"Jump Landing Sound" by MentalSanityOff <https://opengameart.org/content/jump-landing-sound>. Licensed CC0. "dsoof.wav".

"10. Effort Grunt Male" by VoiceBosch <https://opengameart.org/content/effort-sounds-male-audio-pack>. Licensed CC-BY-SA 4.0. "dsfirexpl.wav".

"Completion Sound" by Brandon Morris <https://opengameart.org/content/completion-sound>. Licensed CC0 or OGA-BY 3.0. "dsitemup.wav".

Jumping mechanics are cribbed from Jumpwad. Read an explanation here: [JUMPWAD deh summary](https://rbkz.blogspot.com/2022/06/jumpwad-deh-summary.html).

Bugs
----

Adding Map 02 to the wad seems to mess up Map 01's rendering. Don't know if this is an issue with Deutex, Eureka, or something about the geometry. Its a strange problem I'll have to fix later. Submit an issue if you know what's doing this!

The coin sprites are supposed to loop instead of oscillate. Likely an oversight in my DEH9000 script that I can solve later.
