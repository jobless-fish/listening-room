# Audio sources

- **Water** (`click_water`, the water on Dana's tape): grains of lib/freesound_community-sea-wave-34088, low-passed and shaped into small slaps (tools/make_audio.py water()).
- **Procedural** (`tools/make_audio.py`, `../audio/voice/babble.py`): all voices, ambience loops (rain, house, upstairs, attic, wind, motor, hiss), most one-shots, Dana's tape.
- **User-supplied recordings** (Pixabay sound effects, Pixabay Content License: free to use in a game, no attribution required, do not redistribute the files on their own). Converted to mono Ogg and loudness-normalised:

| In game | Source file |
|---|---|
| sfx/door_open | dragon-studio-opening-door-450444 |
| sfx/door_open_slow | dragon-studio-open-door-stock-sfx-454246 |
| sfx/creak | dragon-studio-door-creaking-335491 (first 3.2 s) |
| sfx/knock | universfield-door-knock-291150 |
| sfx/door_slam | dragon-studio-door-slam-478362 (reserved) |
| sfx/phone_ring | gautawa-old-phone-ring-272648 (reserved for P5) |
| sfx/whale | dragon-studio-haunting-whale-song-515260 (ghost tape, first flash) |
| sfx/alien | dragon-studio-deep-sea-alien-sound-487681 (ghost tape flashes) |
| amb/static | universfield-tv-static-noise-152056 (ghost tape bed, tape-restore noise) |
| amb/underwater | dragon-studio-deep-sea-underwater-ambience-482888 (first 60 s, under the ghost tape) |
| sfx/lightning_a | u_39xav15uou-lightning-237994 (lead silence cut, 11 s; storm in the rain, title) |
| sfx/lightning_b | samc44-lightning-189909 (lead silence cut, 9.5 s) |
| sfx/duct_tape | floraphonic-duct-tape-3-183995 (evidence taped to the board) |
| sfx/glitch_hd | virtual_vibes-glitch-sound-effect-hd-379466 (ghost-tape flashes; low-passed, tape wow and a short echo added so it reads analog) |
| amb/vinyl | sdanezis-lo-fi-vinyl-crackle-with-subtle-room-tone-2-586295 (+loudness, seamless 9.9 s loop; title bed, ch3 ending, dream) |
| sfx/glass_break | dragon-studio-glass-breaking-504033 (tail trimmed; the dream clock overshoots) |
| sfx/ghostbreath | freesound_community-ghostbreath1-107236 (ch2 end: the study door opens by itself; ghost tape start) |
| sfx/breath_in, sfx/breath_out | freesound_community-breathe-in-breathe-out-101088 (split at 0.95 s; dream breath clock, ghost tape end) |
| amb/breath_loop | yoo_game_art-normal-breath-loop-400151 (seamless 3.2 s loop; breathing under the ghost tape) |
| amb/eerie_wind | dragon-studio-eerie-wind-478386 (seamless 11.1 s loop; chapter cards, end cards, the dream) |
| sfx/whale (again) | dragon-studio-haunting-whale-song-515260 (same source as before; also the dream door) |
| amb/fluorescent | freesound_community-flourescent-light-29596 (reserved) |

`lib/` keeps the untouched originals reserved for later chapters: cry, wet squelch, hit flesh, bone crack, squishy gore
(ch4 County Road 9, H08 nightmare), sea waves and seagulls (dock, day), indoor/city crowd and church bell (Pete's newsroom, town).
The "morning pee" and "spaghetti swish" files were not used.

Before an itch.io release, re-check each file's page on Pixabay for its current licence terms.

## Music

| file | source |
|---|---|
| music/lakehouse_midnight | "The Lakehouse at Midnight", instrumental, made by the project owner with Suno (2026-12-07); loudness-normalised. Title screen and end cards. Check the Suno plan's commercial terms before release. |
| sfx/title_glitch, title_flicker, title_leave | virtual_vibes-digital-error-sfx-400943 (title screen: ghost sting, lamp flicker, start-game cut; high shelf cut, tape wow, low thump and short room tail added; tools/make_title_glitch.py, source in audio_src/) |
