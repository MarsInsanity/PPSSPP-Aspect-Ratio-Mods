# PPSSPP Aspect Ratio Cheats

Cheats that fix the 3D in PSP games on screens that are not 16:9. The PSP renders at 480x272, so on a narrower screen you either get black bars or a squashed picture. These cheats change the game's own camera so that the 3D looks correct once the picture is stretched to fill the screen.

Based on the [PPSSPP forum thread](https://forums.ppsspp.org/showthread.php?tid=26189) and [squalle0nhart/aspect_ratio_mod](https://github.com/squalle0nhart/aspect_ratio_mod).

## Which ratio do I need?

| Ratio | Devices |
|---|---|
| **5:3** | Anbernic RG552 |
| **3:2** | MagicX One 35, AYANEO Pocket Micro, KONKR Pocket Advance |
| **4:3** | R36S, Anbernic RG477M, Anbernic RG476H, Retroid Pocket Nova, Miniloong Pocket 1 |
| **8:7** | Retroid Pocket Mini V2 |

## How to use

1. Copy the game's `.ini` from [`PPSSPP/`](PPSSPP) to `PSP/Cheats/` on your device (create the folder if it is missing). The file name must match the game ID.
2. In PPSSPP, turn on **Settings > System > Enable cheats**.
3. Start the game, open the pause menu, choose **Cheats** and tick **one** ratio only.
4. In **Settings > Graphics > Display layout & effects**, turn on **Stretch**.
5. If nothing changes, restart the game. Some games read the value only while booting or loading a level, and save states made without the cheat can keep the old value.
6. If you use RetroAchievements with **Hardcore mode** on, PPSSPP blocks all cheats in games that have achievements. Turn Hardcore mode off for those games.

To go back, tick the **PSP 16:9** entry, or disable the cheat and restart the game.

## Good to know

- Menus, videos and the HUD are 2D and will still look stretched. Only the 3D is corrected.
- The vertical view is kept and the sides are cropped, so nothing pops in at the edges of the screen. In side-scrollers you see less of the level to the left and right.
- Games whose HUD or menus are themselves drawn in 3D get those cropped at the sides too. Where the HUD has its own camera, the cheat leaves it alone; otherwise the game is marked ⚠️.
- Many cheats are a small code hook instead of a single value. It rescales the game's 3D projection where the game builds it, and stores its code in memory PPSSPP keeps free (`0x08801000`). Each hook first checks that the game's original instruction is fully in place, so it does nothing on a different version of the game or while the game is still loading that code.
- Hooks mark a matrix once they have rescaled it, so a game that passes the same matrix through two hooked paths is never squeezed twice.
- Cheats that change a single aspect value only write it while the game is still using its original value (or one of these ratios), so they never overwrite memory the game has reused for something else.
- Markers that a game draws over 3D objects (arrows, name tags) can sit slightly off to the side in games that use a hook.
- Tested with PPSSPP 1.20.4 on Windows. The hooks are written for PPSSPP and are not meant for a real PSP.
- **Tested** ✅ means the real cheat file was run in PPSSPP and the projection matrix the game sent to the GPU was measured at each ratio. ⚠️ means it works with a limitation, see the note. Blank means the values are calculated from the original 16:9/21:9 codes and have not been run yet.

## Games

<!-- games:begin -->
Total games: **478**

| Game | Game ID | 5:3 | 3:2 | 4:3 | 8:7 | Tested | Notes |
|---|---|:-:|:-:|:-:|:-:|:-:|---|
| 007:From Russia With Love | [`ULUS10080`](PPSSPP/ULUS10080.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| 2010 FIFA World Cup South Africa | [`ULUS10504`](PPSSPP/ULUS10504.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| 300: March to Glory | [`ULUS10241`](PPSSPP/ULUS10241.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| 50 Cent: Bulletproof - G-Unit Edition | [`ULUS10128`](PPSSPP/ULUS10128.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| 7th Dragon 2020 | [`NPJH50459`](PPSSPP/NPJH50459.ini) | ✅ | ✅ | ✅ | ✅ |  |  |
| Ace Combat X: Skies of Deception | [`ULUS10176`](PPSSPP/ULUS10176.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Ace Combat: Joint Assault | [`ULUS10511`](PPSSPP/ULUS10511.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Aedis Eclipse: Generation of Chaos | [`ULUS10242`](PPSSPP/ULUS10242.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| After Burner: Black Falcon | [`ULUS10244`](PPSSPP/ULUS10244.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Alien Syndrome | [`ULUS10245`](PPSSPP/ULUS10245.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Aliens vs. Predator: Requiem | [`ULUS10327`](PPSSPP/ULUS10327.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Ape Escape Academy | [`UCUS98619`](PPSSPP/UCUS98619.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Ape Escape: On the Loose | [`UCUS98609`](PPSSPP/UCUS98609.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Archer Maclean's Mercury | [`ULUS10017`](PPSSPP/ULUS10017.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Armored Core: Formula Front Extreme Battle | [`ULUS10034`](PPSSPP/ULUS10034.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Army of Two: The 40th Day | [`ULUS10472`](PPSSPP/ULUS10472.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Assassin's Creed: Bloodlines | [`ULES01367`](PPSSPP/ULES01367.ini) | ✅ | ✅ | ✅ | ✅ |  |  |
| Assassin's Creed: Bloodlines | [`ULUS10455`](PPSSPP/ULUS10455.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Astro Boy: The Video Game | [`ULUS10454`](PPSSPP/ULUS10454.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Atari Classics Evolved | [`ULUS10325`](PPSSPP/ULUS10325.ini) | ✅ | ✅ | ✅ | ✅ | ⚠️ | Only the 3D menus were reached in testing |
| ATV Offroad Fury Pro | [`UCUS98648`](PPSSPP/UCUS98648.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| ATV Offroad Fury: Blazin' Trails | [`UCUS98603`](PPSSPP/UCUS98603.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| B-Boy | [`ULUS10363`](PPSSPP/ULUS10363.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Bakugan: Defenders of the Core | [`ULUS10536`](PPSSPP/ULUS10536.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| BattleZone | [`ULUS10156`](PPSSPP/ULUS10156.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| BEN 10 Alien Force: Vilgax Attacks | [`ULUS10488`](PPSSPP/ULUS10488.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Ben 10: Alien Force | [`ULUS10387`](PPSSPP/ULUS10387.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| BEN 10: Protector of Earth | [`ULUS10307`](PPSSPP/ULUS10307.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Ben 10: Ultimate Alien - Cosmic Destruction | [`ULUS10542`](PPSSPP/ULUS10542.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Beowulf | [`ULUS10329`](PPSSPP/ULUS10329.ini) | ✅ | ✅ | ✅ | ✅ | ✅ | code scales the whole viewport, HUD included; side HUD icons crop at narrow ratios |
| Blitz: Overtime | [`ULUS10200`](PPSSPP/ULUS10200.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Bomberman | [`ULUS10121`](PPSSPP/ULUS10121.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Bomberman Land | [`ULUS10319`](PPSSPP/ULUS10319.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Bounty Hounds | [`ULUS10161`](PPSSPP/ULUS10161.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Brandish The Dark Revenant | [`NPUH10195`](PPSSPP/NPUH10195.ini) | ✅ | ✅ | ✅ | ✅ |  |  |
| Brave Story: New Traveler | [`ULUS10279`](PPSSPP/ULUS10279.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Brooktown High | [`ULUS10257`](PPSSPP/ULUS10257.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Brothers in Arms: D-Day | [`ULUS10193`](PPSSPP/ULUS10193.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Brunswick Pro Bowling | [`ULUS10283`](PPSSPP/ULUS10283.ini) | ✅ | ✅ | ✅ | ✅ | ✅ | Plays with the device held vertically |
| Bubble Bobble Evolution | [`ULUS10143`](PPSSPP/ULUS10143.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Burnout Dominator | [`ULUS10236`](PPSSPP/ULUS10236.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Burnout Legends | [`ULUS10025`](PPSSPP/ULUS10025.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Buzz! Master Quiz | [`UCUS98729`](PPSSPP/UCUS98729.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Cabela's African Safari | [`ULUS10175`](PPSSPP/ULUS10175.ini) | ✅ | ✅ | ✅ | ✅ | ⚠️ | HUD is drawn in 3D, so its outer edges are cropped |
| Cabela's Dangerous Hunts: Ultimate Challenge | [`ULUS10106`](PPSSPP/ULUS10106.ini) | ✅ | ✅ | ✅ | ✅ | ⚠️ | Menus are drawn in 3D, so their outer edges are cropped |
| Cabela's Legendary Adventures | [`ULUS10385`](PPSSPP/ULUS10385.ini) | ✅ | ✅ | ✅ | ✅ | ⚠️ | Pause menu is drawn in 3D, so its outer edges are cropped |
| Cabela's North American Adventures | [`ULUS10533`](PPSSPP/ULUS10533.ini) | ✅ | ✅ | ✅ | ✅ | ⚠️ | Menus are drawn in 3D, so their outer edges are cropped |
| Call of Duty: Roads to Victory | [`ULUS10218`](PPSSPP/ULUS10218.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Castlevania: The Dracula X Chronicles | [`ULUS10277`](PPSSPP/ULUS10277.ini) | ✅ | ✅ | ✅ | ✅ | ✅ | Side-scroller: less of the level is visible to the left and right |
| Chili Con Carnage | [`ULUS10216`](PPSSPP/ULUS10216.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| CID the Dummy | [`ULUS10356`](PPSSPP/ULUS10356.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Cloudy with a Chance of Meatballs | [`ULUS10444`](PPSSPP/ULUS10444.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Coded Arms | [`ULUS10019`](PPSSPP/ULUS10019.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Coded Arms: Contagion | [`ULUS10184`](PPSSPP/ULUS10184.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Colin McRae Rally 2005 Plus | [`ULES00111`](PPSSPP/ULES00111.ini) | ✅ | ✅ | ✅ | ✅ |  |  |
| Crash of The Titans | [`ULUS10304`](PPSSPP/ULUS10304.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Crash Tag Team Racing | [`ULUS10044`](PPSSPP/ULUS10044.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Crash: Mind over Mutant | [`ULUS10377`](PPSSPP/ULUS10377.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Crazy Taxi: Fare Wars | [`ULUS10273`](PPSSPP/ULUS10273.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Crisis Core Final Fantasy VII | [`ULUS10336`](PPSSPP/ULUS10336.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Crush | [`ULUS10238`](PPSSPP/ULUS10238.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Cube | [`ULUS10223`](PPSSPP/ULUS10223.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Dante's Inferno | [`ULUS10469`](PPSSPP/ULUS10469.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Dave Mirra BMX Challenge | [`ULUS10204`](PPSSPP/ULUS10204.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Daxter | [`UCUS98618`](PPSSPP/UCUS98618.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Dead Head Fred | [`ULUS10288`](PPSSPP/ULUS10288.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Dead or Alive: Paradise | [`ULUS10521`](PPSSPP/ULUS10521.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Dead to Rights: Reckoning | [`ULUS10023`](PPSSPP/ULUS10023.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Death Jr. | [`ULUS10027`](PPSSPP/ULUS10027.ini) | ✅ | ✅ | ✅ | ✅ | ⚠️ | Pause menu and HUD are drawn in 3D, so their outer edges are cropped |
| Death Jr. 2: Root of Evil | [`ULUS10157`](PPSSPP/ULUS10157.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Def Jam: Fight for NY - The Takeover | [`ULUS10100`](PPSSPP/ULUS10100.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Despicable Me: The Game | [`ULUS10534`](PPSSPP/ULUS10534.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Digimon World Re:Digitize | [`NPJH50588`](PPSSPP/NPJH50588.ini) | ✅ | ✅ | ✅ | ✅ |  |  |
| DiRT 2 | [`ULUS10471`](PPSSPP/ULUS10471.ini) | ✅ | ✅ | ✅ | ✅ | ⚠️ | Only menus were reached in testing |
| Disgaea 2: Dark Hero Days | [`ULUS10461`](PPSSPP/ULUS10461.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Disgaea: Afternoon of Darkness | [`ULUS10308`](PPSSPP/ULUS10308.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Disney Pirates of the Caribbean: At World's End | [`ULUS10252`](PPSSPP/ULUS10252.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Disney TRON: Evolution | [`ULUS10548`](PPSSPP/ULUS10548.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Disney-Pixar Cars | [`ULUS10073`](PPSSPP/ULUS10073.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Disney-Pixar Cars 2 | [`UCUS98766`](PPSSPP/UCUS98766.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Disney-Pixar Ratatouille | [`ULUS10247`](PPSSPP/ULUS10247.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Disney-Pixar Toy Story 3 | [`ULUS10507`](PPSSPP/ULUS10507.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Disney-Pixar Up | [`ULUS10430`](PPSSPP/ULUS10430.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Disney-Pixar WALL-E | [`ULUS10350`](PPSSPP/ULUS10350.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Dissidia 012 Final Fantasy | [`ULUS10566`](PPSSPP/ULUS10566.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Dissidia Final Fantasy | [`ULUS10437`](PPSSPP/ULUS10437.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Dragon Ball Z: Shin Budokai | [`ULUS10081`](PPSSPP/ULUS10081.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Dragon Ball Z: Shin Budokai - Another Road | [`ULUS10234`](PPSSPP/ULUS10234.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Dragon Ball Z: Tenkaichi Tag Team | [`ULUS10537`](PPSSPP/ULUS10537.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Dragonball: Evolution | [`ULUS10415`](PPSSPP/ULUS10415.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| DreamWorks Megamind: The Blue Defender | [`ULUS10520`](PPSSPP/ULUS10520.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| DreamWorks Over the Hedge: Hammy Goes Nuts! | [`ULUS10187`](PPSSPP/ULUS10187.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| DreamWorks Shrek the Third | [`ULUS10248`](PPSSPP/ULUS10248.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| DreamWorks Shrek: Smash n' Crash Racing | [`ULUS10194`](PPSSPP/ULUS10194.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Driver 76 | [`ULUS10235`](PPSSPP/ULUS10235.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Dungeon Explorer Warriors of Ancient Arts | [`ULUS10289`](PPSSPP/ULUS10289.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Dungeon Siege: Throne of Agony | [`ULUS10177`](PPSSPP/ULUS10177.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Dungeons & Dragons: Tactics | [`ULUS10232`](PPSSPP/ULUS10232.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Dynasty Warriors | [`ULUS10004`](PPSSPP/ULUS10004.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Dynasty Warriors Vol. 2 | [`ULUS10170`](PPSSPP/ULUS10170.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Dynasty Warriors: Strikeforce | [`ULUS10416`](PPSSPP/ULUS10416.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Exit | [`ULUS10074`](PPSSPP/ULUS10074.ini) | ✅ | ✅ | ✅ | ✅ | ⚠️ | Only menus were reached in testing |
| EyePet | [`UCUS98759`](PPSSPP/UCUS98759.ini) | ✅ | ✅ | ✅ | ✅ | ⚠️ | Only the intro was reached (the game needs the PSP camera) |
| F1 2009 | [`ULUS10449`](PPSSPP/ULUS10449.ini) | ✅ | ✅ | ✅ | ✅ | ⚠️ | Only menus were reached in testing |
| Fading Shadows | [`ULUS10344`](PPSSPP/ULUS10344.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Family Guy: Video Game! | [`ULUS10185`](PPSSPP/ULUS10185.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Fat Princess: Fistful of Cake | [`UCUS98740`](PPSSPP/UCUS98740.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Fate-Extra | [`ULUS10576`](PPSSPP/ULUS10576.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| FIFA 14: Edicion Legado | [`ULUS10655`](PPSSPP/ULUS10655.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| FIFA Soccer | [`ULUS10011`](PPSSPP/ULUS10011.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| FIFA Soccer 06 | [`ULUS10029`](PPSSPP/ULUS10029.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| FIFA Soccer 07 | [`ULUS10112`](PPSSPP/ULUS10112.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| FIFA Soccer 08 | [`ULUS10293`](PPSSPP/ULUS10293.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| FIFA Soccer 09 | [`ULUS10369`](PPSSPP/ULUS10369.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| FIFA Soccer 10 | [`ULUS10464`](PPSSPP/ULUS10464.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| FIFA Soccer 11 | [`ULUS10550`](PPSSPP/ULUS10550.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| FIFA Soccer 12 | [`ULUS10583`](PPSSPP/ULUS10583.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| FIFA Soccer 13 | [`ULUS10595`](PPSSPP/ULUS10595.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| FIFA Street 2 | [`ULUS10067`](PPSSPP/ULUS10067.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Fight Night Round 3 | [`ULUS10066`](PPSSPP/ULUS10066.ini) | ✅ | ✅ | ✅ | ✅ | ⚠️ | Only menus were reached in testing |
| Final Fantasy Type-0 | [`NPJH50443`](PPSSPP/NPJH50443.ini) | ✅ | ✅ | ✅ | ✅ |  |  |
| FlatOut: Head On | [`ULUS10328`](PPSSPP/ULUS10328.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Ford Bold Moves Street Racing | [`ULUS10159`](PPSSPP/ULUS10159.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Ford Racing: Off Road | [`ULUS10326`](PPSSPP/ULUS10326.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Frantix | [`ULUS10039`](PPSSPP/ULUS10039.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Frogger: Helmet Chaos | [`ULUS10026`](PPSSPP/ULUS10026.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Full Auto 2: Battlelines | [`ULUS10220`](PPSSPP/ULUS10220.ini) | ✅ | ✅ | ✅ | ✅ | ✅ | Restart the game after switching ratio |
| G-Force | [`ULUS10439`](PPSSPP/ULUS10439.ini) | ✅ | ✅ | ✅ | ✅ | ✅ | Restart the game after switching ratio |
| G.I. Joe: The Rise of Cobra | [`ULUS10435`](PPSSPP/ULUS10435.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Gangs of London | [`UCUS98617`](PPSSPP/UCUS98617.ini) | ✅ | ✅ | ✅ | ✅ | ⚠️ | Only menus were reached in testing |
| Ghost in the Shell: Stand Alone Complex | [`ULUS10020`](PPSSPP/ULUS10020.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Ghost Rider | [`ULUS10210`](PPSSPP/ULUS10210.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Ghostbusters: The Video Game | [`ULUS10486`](PPSSPP/ULUS10486.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Gitaroo Man Lives! | [`ULUS10207`](PPSSPP/ULUS10207.ini) | ✅ | ✅ | ✅ | ✅ |  |  |
| Gladiator Begins | [`ULUS10528`](PPSSPP/ULUS10528.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| GOD Eater 2 | [`NPJH50832`](PPSSPP/NPJH50832.ini) | ✅ | ✅ | ✅ | ✅ |  |  |
| God Eater Burst [JP] | [`NPJH50352`](PPSSPP/NPJH50352.ini) | ✅ | ✅ | ✅ | ✅ |  |  |
| God of War: Chains of Olympus | [`UCUS98653`](PPSSPP/UCUS98653.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| God of War: Ghost of Sparta | [`UCUS98737`](PPSSPP/UCUS98737.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| GODS Eater Burst | [`ULUS10563`](PPSSPP/ULUS10563.ini) | ✅ | ✅ | ✅ | ✅ |  |  |
| Gran Turismo | [`UCUS98632`](PPSSPP/UCUS98632.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Grand Theft Auto: Chinatown Wars | [`ULUS10490`](PPSSPP/ULUS10490.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Grand Theft Auto: Liberty City Stories | [`ULUS10041`](PPSSPP/ULUS10041.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Grand Theft Auto: Vice City Stories | [`ULUS10160`](PPSSPP/ULUS10160.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Gretzky NHL 06 | [`UCUS98627`](PPSSPP/UCUS98627.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Gun | [`ULES00484`](PPSSPP/ULES00484.ini) | ✅ | ✅ | ✅ | ✅ |  |  |
| GUN | [`ULUS10158`](PPSSPP/ULUS10158.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Gurumin: A Monstrous Adventure | [`ULUS10228`](PPSSPP/ULUS10228.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Hakuoki: Warriors of the Shinsengumi | [`ULUS10651`](PPSSPP/ULUS10651.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Hammerin' Hero | [`ULUS10392`](PPSSPP/ULUS10392.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Hannah Montana: Rock Out the Show | [`ULUS10431`](PPSSPP/ULUS10431.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Hannspree Ten Kate Honda: SBK Superbike World Championship | [`ULUS10300`](PPSSPP/ULUS10300.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Hard Rock Casino | [`ULUS10181`](PPSSPP/ULUS10181.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Harry Potter and the Half-Blood Prince | [`ULUS10381`](PPSSPP/ULUS10381.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Harry Potter and the Order of the Phoenix | [`ULUS10261`](PPSSPP/ULUS10261.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Heatseeker | [`ULUS10259`](PPSSPP/ULUS10259.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Hellboy: The Science of Evil | [`ULUS10301`](PPSSPP/ULUS10301.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Hexyz Force | [`ULUS10506`](PPSSPP/ULUS10506.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Hot Shots Golf: Open Tee | [`UCUS98614`](PPSSPP/UCUS98614.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Hot Shots Golf: Open Tee 2 | [`UCUS98693`](PPSSPP/UCUS98693.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Hot Shots Tennis: Get a Grip | [`UCUS98701`](PPSSPP/UCUS98701.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Hot Wheels: Ultimate Racing | [`ULUS10239`](PPSSPP/ULUS10239.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| IL-2 Sturmovik: Birds of Prey | [`ULUS10476`](PPSSPP/ULUS10476.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Indiana Jones and the Staff of Kings | [`ULUS10316`](PPSSPP/ULUS10316.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Initial D Street Stage | [`ULJM05093`](PPSSPP/ULJM05093.ini) | ✅ | ✅ | ✅ | ✅ |  |  |
| Innocent Life: A Futuristic Harvest Moon | [`ULUS10219`](PPSSPP/ULUS10219.ini) | ✅ | ✅ | ✅ | ✅ | ⚠️ | Menus and dialog windows are drawn in 3D, so their outer edges are cropped |
| Iron Man | [`ULUS10347`](PPSSPP/ULUS10347.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Iron Man 2 | [`ULUS10497`](PPSSPP/ULUS10497.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Jackass: The Game | [`ULUS10303`](PPSSPP/ULUS10303.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Jak and Daxter: The Lost Frontier | [`UCUS98634`](PPSSPP/UCUS98634.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| James Cameron's Avatar: The Game | [`ULUS10451`](PPSSPP/ULUS10451.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Jeanne d'Arc | [`UCUS98700`](PPSSPP/UCUS98700.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Juiced 2: Hot Import Nights | [`ULUS10312`](PPSSPP/ULUS10312.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Juiced: Eliminator | [`ULUS10090`](PPSSPP/ULUS10090.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Justice League Heroes | [`ULUS10214`](PPSSPP/ULUS10214.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Kao Challengers | [`ULUS10085`](PPSSPP/ULUS10085.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Kenka Bancho: Badass Rumble | [`ULUS10442`](PPSSPP/ULUS10442.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Killzone: Liberation | [`UCUS98646`](PPSSPP/UCUS98646.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Kingdom Hearts Birth by Sleep Final Mix | [`ULJM05775`](PPSSPP/ULJM05775.ini) | ✅ | ✅ | ✅ | ✅ |  |  |
| Kingdom Hearts: Birth by Sleep | [`ULUS10505`](PPSSPP/ULUS10505.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Kingdom of Paradise | [`UCUS98623`](PPSSPP/UCUS98623.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Lara Croft Tomb Raider: Anniversary | [`ULUS10253`](PPSSPP/ULUS10253.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Lara Croft Tomb Raider: Legend | [`ULUS10110`](PPSSPP/ULUS10110.ini) | ✅ | ✅ | ✅ | ✅ | ✅ | Restart the game after switching ratio |
| Legend of the Dragon | [`ULUS10250`](PPSSPP/ULUS10250.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| LEGO Batman: The Videogame | [`ULUS10380`](PPSSPP/ULUS10380.ini) | ✅ | ✅ | ✅ | ✅ | ⚠️ | Part of the HUD is drawn in 3D, so its outer edge can be cropped |
| LEGO Harry Potter: Years 1-4 | [`ULUS10500`](PPSSPP/ULUS10500.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| LEGO Indiana Jones 2 | [`ULUS10487`](PPSSPP/ULUS10487.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Lego Indiana Jones 2: The Adventures Continues | [`ULES01370`](PPSSPP/ULES01370.ini) | ✅ | ✅ | ✅ | ✅ |  |  |
| LEGO Indiana Jones: The Original Adventures | [`ULUS10365`](PPSSPP/ULUS10365.ini) | ✅ | ✅ | ✅ | ✅ | ⚠️ | Part of the HUD is drawn in 3D, so its outer edge can be cropped |
| LEGO Pirates of The Caribbean The Video Game | [`ULUS10575`](PPSSPP/ULUS10575.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| LEGO Star Wars II The Original Trilogy | [`ULUS10155`](PPSSPP/ULUS10155.ini) | ✅ | ✅ | ✅ | ✅ | ⚠️ | Part of the HUD is drawn in 3D, so its outer edge can be cropped |
| LEGO Star Wars III The Clone Wars | [`ULUS10531`](PPSSPP/ULUS10531.ini) | ✅ | ✅ | ✅ | ✅ | ✅ | Restart the game after switching ratio |
| Lemmings | [`UCUS98647`](PPSSPP/UCUS98647.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| LittleBigPlanet | [`UCUS98744`](PPSSPP/UCUS98744.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Lord of Apocalypse | [`NPJH50503`](PPSSPP/NPJH50503.ini) | ✅ | ✅ | ✅ | ✅ |  |  |
| Lord of Arcana | [`ULUS10479`](PPSSPP/ULUS10479.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Lunar: Silver Star Harmony | [`ULUS10482`](PPSSPP/ULUS10482.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| M.A.C.H.: Modified Air Combat Heroes | [`ULUS10180`](PPSSPP/ULUS10180.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Madden NFL 07 | [`ULUS10117`](PPSSPP/ULUS10117.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Madden NFL 08 | [`ULUS10275`](PPSSPP/ULUS10275.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Madden NFL 09 | [`ULUS10352`](PPSSPP/ULUS10352.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Madden NFL 10 | [`ULUS10441`](PPSSPP/ULUS10441.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Madden NFL 11 | [`ULUS10541`](PPSSPP/ULUS10541.ini) | ✅ | ✅ | ✅ | ✅ | ⚠️ | Menus that show 3D players stay at 16:9; gameplay is corrected |
| Madden NFL 12 | [`ULUS10581`](PPSSPP/ULUS10581.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Major League Baseball 2K12 | [`ULUS10591`](PPSSPP/ULUS10591.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Major League Baseball 2K7 | [`ULUS10229`](PPSSPP/ULUS10229.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Major League Baseball 2K9 | [`ULUS10413`](PPSSPP/ULUS10413.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Mana Khemia: Student Alliance | [`ULUS10408`](PPSSPP/ULUS10408.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Marvel Nemesis: Rise of the Imperfects | [`ULUS10033`](PPSSPP/ULUS10033.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Marvel Super Hero Squad | [`ULUS10485`](PPSSPP/ULUS10485.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Marvel Trading Card Game | [`ULUS10196`](PPSSPP/ULUS10196.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Marvel Ultimate Alliance | [`ULUS10167`](PPSSPP/ULUS10167.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Marvel Ultimate Alliance 2 | [`ULUS10421`](PPSSPP/ULUS10421.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Me & My Katamari | [`ULUS10094`](PPSSPP/ULUS10094.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Medal of Honor: Heroes | [`ULUS10141`](PPSSPP/ULUS10141.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Medal of Honor: Heroes 2 | [`ULUS10310`](PPSSPP/ULUS10310.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| MediEvil Resurrection | [`UCUS98620`](PPSSPP/UCUS98620.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Mega Man: Maverick Hunter X | [`ULUS10068`](PPSSPP/ULUS10068.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Mega Man: Powered Up | [`ULUS10091`](PPSSPP/ULUS10091.ini) | ✅ | ✅ | ✅ | ✅ | ✅ | Side-scroller: less of the level is visible to the left and right |
| Mercury Meltdown | [`ULUS10133`](PPSSPP/ULUS10133.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Metal Gear Ac!d | [`ULUS10006`](PPSSPP/ULUS10006.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Metal Gear Solid Peace Walker | [`ULUS10509`](PPSSPP/ULUS10509.ini) | ✅ | ✅ | ✅ | ✅ | ✅ | The older 16:9, 21:9 and 32:9 codes in this file are from the original repo and were not tested |
| Metal Gear Solid Portable OPS | [`ULUS10202`](PPSSPP/ULUS10202.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Metal Gear Solid: Digital Graphic Novel | [`ULUS10108`](PPSSPP/ULUS10108.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Miami Vice: The Game | [`ULUS10109`](PPSSPP/ULUS10109.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Michael Jackson: The Experience | [`ULUS10564`](PPSSPP/ULUS10564.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Micro Machines V4 | [`ULUS10129`](PPSSPP/ULUS10129.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Midnight Club 3: DUB Edition | [`ULUS10021`](PPSSPP/ULUS10021.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Midnight Club: L.A. Remix | [`ULUS10383`](PPSSPP/ULUS10383.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Mimana: IYAR Chronicle | [`ULUS10492`](PPSSPP/ULUS10492.ini) | ✅ | ✅ | ✅ | ✅ | ✅ | Restart the game after switching ratio |
| MLB | [`UCUS98605`](PPSSPP/UCUS98605.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| MLB 06: The Show | [`UCUS98624`](PPSSPP/UCUS98624.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| MLB 07: The Show | [`UCUS98667`](PPSSPP/UCUS98667.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| MLB 08: The Show | [`UCUS98696`](PPSSPP/UCUS98696.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| MLB 09: The Show | [`UCUS98730`](PPSSPP/UCUS98730.ini) | ✅ | ✅ | ✅ | ✅ | ⚠️ | PPSSPP can freeze this game after a few minutes whenever cheats are enabled, even with no code ticked |
| MLB 10: The Show | [`UCUS98742`](PPSSPP/UCUS98742.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| MLB 11: The Show | [`UCUS98758`](PPSSPP/UCUS98758.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| ModNation Racers | [`UCUS98741`](PPSSPP/UCUS98741.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Monster Hunter Freedom (US) | [`ULUS10084`](PPSSPP/ULUS10084.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Monster Hunter Freedom 2 | [`ULUS10266`](PPSSPP/ULUS10266.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Monster Hunter Freedom Unite | [`ULUS10391`](PPSSPP/ULUS10391.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Monster Hunter Portable 2nd G [JP] | [`ULJM05500`](PPSSPP/ULJM05500.ini) | ✅ | ✅ | ✅ | ✅ |  |  |
| Monster Hunter Portable 3rd [PSP] | [`ULJM05800`](PPSSPP/ULJM05800.ini) | ✅ | ✅ | ✅ | ✅ |  |  |
| Monster Hunter Portable 3rd HD | [`NPJB40001`](PPSSPP/NPJB40001.ini) | ✅ | ✅ | ✅ | ✅ |  |  |
| Monster Jam: Path of Destruction | [`ULUS10530`](PPSSPP/ULUS10530.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Monster Jam: Urban Assault | [`ULUS10379`](PPSSPP/ULUS10379.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Mortal Kombat: Unchained | [`ULUS10102`](PPSSPP/ULUS10102.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| MotoGP | [`ULUS10153`](PPSSPP/ULUS10153.ini) | ✅ | ✅ | ✅ | ✅ | ✅ | Enable before a race starts; restart the race after switching ratio |
| MTX Mototrax | [`ULUS10138`](PPSSPP/ULUS10138.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| MVP Baseball | [`ULUS10012`](PPSSPP/ULUS10012.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| MX vs. ATV Reflex | [`ULUS10429`](PPSSPP/ULUS10429.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| MX vs. ATV Untamed | [`ULUS10330`](PPSSPP/ULUS10330.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Mystery Dungeon: Shiren The Wanderer 3 Portable | [`ULJS00239`](PPSSPP/ULJS00239.ini) | ✅ | ✅ | ✅ | ✅ |  |  |
| Namco Museum Battle Collection | [`ULUS10035`](PPSSPP/ULUS10035.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Napoleon Dynamite: The Game | [`ULUS10305`](PPSSPP/ULUS10305.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| NARUTO Shippuden: Kizuna Drive | [`ULUS10571`](PPSSPP/ULUS10571.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Naruto Shippuden: Legends - Akatsuki Rising | [`ULUS10447`](PPSSPP/ULUS10447.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Naruto Shippuden: Ultimate Ninja Heroes 3 | [`ULUS10518`](PPSSPP/ULUS10518.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Naruto Shippuden: Ultimate Ninja Impact. | [`ULUS10582`](PPSSPP/ULUS10582.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Naruto: Ultimate Ninja Heroes | [`ULUS10299`](PPSSPP/ULUS10299.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Naruto: Ultimate Ninja Heroes 2 - The Phantom Fortress | [`ULUS10349`](PPSSPP/ULUS10349.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| NASCAR | [`ULUS10122`](PPSSPP/ULUS10122.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Nayuta no Kiseki | [`ULJM06113`](PPSSPP/ULJM06113.ini) | ✅ | ✅ | ✅ | ✅ |  |  |
| NBA 06 | [`UCUS98626`](PPSSPP/UCUS98626.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| NBA 07 | [`UCUS98644`](PPSSPP/UCUS98644.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| NBA 08 | [`UCUS98699`](PPSSPP/UCUS98699.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| NBA 09: The Inside | [`UCUS98715`](PPSSPP/UCUS98715.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| NBA 10: The Inside | [`UCUS98738`](PPSSPP/UCUS98738.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| NBA 2K11 | [`ULUS10552`](PPSSPP/ULUS10552.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| NBA 2K12 | [`ULUS10585`](PPSSPP/ULUS10585.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| NBA 2K13 | [`ULUS10598`](PPSSPP/ULUS10598.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| NBA Ballers: Rebound | [`ULUS10078`](PPSSPP/ULUS10078.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| NBA Live 06 | [`ULUS10030`](PPSSPP/ULUS10030.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| NBA Live 07 | [`ULUS10113`](PPSSPP/ULUS10113.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| NBA Live 08 | [`ULUS10294`](PPSSPP/ULUS10294.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| NBA Live 09 | [`ULUS10370`](PPSSPP/ULUS10370.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| NBA Street Showdown | [`ULUS10010`](PPSSPP/ULUS10010.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| NCAA Football 09 | [`ULUS10355`](PPSSPP/ULUS10355.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| NCAA Football 10 | [`ULUS10440`](PPSSPP/ULUS10440.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Need for Speed Shift | [`ULUS10462`](PPSSPP/ULUS10462.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Need for Speed: Carbon - Own the City | [`ULUS10114`](PPSSPP/ULUS10114.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Need for Speed: Most Wanted - 5-1-0 | [`ULUS10036`](PPSSPP/ULUS10036.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Need for Speed: ProStreet | [`ULUS10331`](PPSSPP/ULUS10331.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Need for Speed: Undercover | [`ULUS10376`](PPSSPP/ULUS10376.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Need for Speed: Underground Rivals | [`ULUS10007`](PPSSPP/ULUS10007.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Neopets: Petpet Adventures - The Wand of Wishing | [`UCUS98622`](PPSSPP/UCUS98622.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| NFL Street 3 | [`ULUS10135`](PPSSPP/ULUS10135.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| NHL 07 | [`ULUS10131`](PPSSPP/ULUS10131.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| NHRA Drag Racing: Countdown to the Championship | [`ULUS10278`](PPSSPP/ULUS10278.ini) | ✅ | ✅ | ✅ | ✅ | ✅ | Restart the game after switching ratio |
| Nickelodeon Avatar: The Last Airbender | [`ULUS10165`](PPSSPP/ULUS10165.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Nickelodeon SpongeBob SquarePants: The Yellow Avenger | [`ULUS10092`](PPSSPP/ULUS10092.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Nickelodeon SpongeBob's Truth or Square | [`ULUS10478`](PPSSPP/ULUS10478.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Ninja Katsugeki - Tenchu San Portable | [`ULJM05505`](PPSSPP/ULJM05505.ini) | — | ✅ | ✅ | — |  |  |
| ObsCure: The Aftermath | [`ULUS10484`](PPSSPP/ULUS10484.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Online Chess Kingdoms | [`ULUS10179`](PPSSPP/ULUS10179.ini) | ✅ | ✅ | ✅ | ✅ | ✅ | Restart the game after switching ratio |
| Open Season | [`ULUS10152`](PPSSPP/ULUS10152.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Outrun 2006 Coast 2 Coast | [`ULUS10064`](PPSSPP/ULUS10064.ini) | ✅ | ✅ | ✅ | ✅ |  |  |
| Pac-Man World 3 | [`ULUS10055`](PPSSPP/ULUS10055.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Pac-Man World Rally | [`ULUS10149`](PPSSPP/ULUS10149.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| PaRappa the Rapper | [`UCUS98702`](PPSSPP/UCUS98702.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Payout: Poker & Casino | [`ULUS10118`](PPSSPP/ULUS10118.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| PDC World Championship Darts | [`ULUS10386`](PPSSPP/ULUS10386.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| PES 2008: Pro Evolution Soccer | [`ULUS10320`](PPSSPP/ULUS10320.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| PES 2009: Pro Evolution Soccer | [`ULUS10388`](PPSSPP/ULUS10388.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| PES 2011: Pro Evolution Soccer | [`ULUS10554`](PPSSPP/ULUS10554.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| PES 2012: Pro Evolution Soccer | [`ULUS10586`](PPSSPP/ULUS10586.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| PES 2013: Pro Evolution Soccer | [`ULUS10597`](PPSSPP/ULUS10597.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| PES 2014 [EUR] | [`ULES01597`](PPSSPP/ULES01597.ini) | ✅ | ✅ | ✅ | ✅ |  |  |
| PES 2014: Pro Evolution Soccer | [`ULUS10654`](PPSSPP/ULUS10654.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Peter Jackson's King Kong: The Official Game of the Movie | [`ULUS10072`](PPSSPP/ULUS10072.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Petz: Dogz Family | [`ULUS10463`](PPSSPP/ULUS10463.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Petz: Hamsterz Bunch | [`ULUS10446`](PPSSPP/ULUS10446.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Phantasy Star Portable | [`ULUS10410`](PPSSPP/ULUS10410.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Phantasy Star Portable 2 | [`ULUS10529`](PPSSPP/ULUS10529.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Phantasy Star Portable 2 Infinity | [`NPJH50332`](PPSSPP/NPJH50332.ini) | ✅ | ✅ | ✅ | ✅ |  |  |
| Phantom Brave: The Hermuda Triangle | [`ULUS10572`](PPSSPP/ULUS10572.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Phineas and Ferb Across the 2nd Dimension | [`NPUG98775`](PPSSPP/NPUG98775.ini) | ✅ | ✅ | ✅ | ✅ |  |  |
| Pimp My Ride | [`ULUS10256`](PPSSPP/ULUS10256.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Pinball Hall of Fame: The Gottlieb Collection | [`ULUS10052`](PPSSPP/ULUS10052.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Pinball Hall of Fame: The Williams Collection | [`ULUS10265`](PPSSPP/ULUS10265.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Pocket Pool | [`ULUS10151`](PPSSPP/ULUS10151.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Pocket Racers | [`ULUS10163`](PPSSPP/ULUS10163.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Power Stone Collection | [`ULUS10171`](PPSSPP/ULUS10171.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Prince of Persia Revelations | [`ULUS10063`](PPSSPP/ULUS10063.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Prince of Persia: Rival Swords | [`ULUS10240`](PPSSPP/ULUS10240.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Prince of Persia: The Forgotten Sands | [`ULUS10480`](PPSSPP/ULUS10480.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Prinny 2: Dawn of Operation Panties, Dood! | [`ULUS10561`](PPSSPP/ULUS10561.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Prinny: Can I Really Be the Hero | [`ULUS10407`](PPSSPP/ULUS10407.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| ProStroke Golf: World Tour 2007 | [`ULUS10209`](PPSSPP/ULUS10209.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| PSP System Kiosk Disc 1 | [`UCUS98642`](PPSSPP/UCUS98642.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| PSP System Kiosk Disc 3: Yellow | [`UCUS98664`](PPSSPP/UCUS98664.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Pursuit Force | [`UCUS98640`](PPSSPP/UCUS98640.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Pursuit Force: Extreme Justice | [`UCUS98703`](PPSSPP/UCUS98703.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Puzzle Scape | [`ULUS10190`](PPSSPP/ULUS10190.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| R-Type Command | [`ULUS10343`](PPSSPP/ULUS10343.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Race Driver 2006 | [`ULUS10096`](PPSSPP/ULUS10096.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Ragnarok Tactics | [`ULUS10594`](PPSSPP/ULUS10594.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Rapala Pro Bass Fishing | [`ULUS10532`](PPSSPP/ULUS10532.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Ratchet & Clank: Size Matters | [`UCUS98633`](PPSSPP/UCUS98633.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Reel Fishing: The Great Outdoors | [`ULUS10166`](PPSSPP/ULUS10166.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Rengoku II: The Stairway to Heaven | [`ULUS10127`](PPSSPP/ULUS10127.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Resistance:Retribution | [`UCUS98668`](PPSSPP/UCUS98668.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Ridge Racer | [`UCES00002`](PPSSPP/UCES00002.ini) | ✅ | ✅ | ✅ | ✅ |  |  |
| Ridge Racer | [`ULUS10001`](PPSSPP/ULUS10001.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Ridge Racer 2 | [`UCES00422`](PPSSPP/UCES00422.ini) | ✅ | ✅ | ✅ | ✅ |  |  |
| Rocky Balboa | [`ULUS10233`](PPSSPP/ULUS10233.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Rush | [`ULUS10174`](PPSSPP/ULUS10174.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| SBK: Superbike World Championship | [`ULUS10395`](PPSSPP/ULUS10395.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Scarface: Money. Power. Respect. | [`ULUS10148`](PPSSPP/ULUS10148.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Secret Agent Clank | [`UCUS98697`](PPSSPP/UCUS98697.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Sega Rally Revo | [`ULUS10311`](PPSSPP/ULUS10311.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Shadow of Destiny | [`ULUS10459`](PPSSPP/ULUS10459.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Shaun White Snowboarding | [`ULUS10399`](PPSSPP/ULUS10399.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Shin Megami Tensei: Persona 1 [US] | [`ULUS10432`](PPSSPP/ULUS10432.ini) | ✅ | ✅ | ✅ | ✅ |  |  |
| Shin Megami Tensei: Persona 3 Portable [US] | [`ULUS10512`](PPSSPP/ULUS10512.ini) | — | ✅ | ✅ | — |  |  |
| Sid Meier's Pirates! | [`ULUS10224`](PPSSPP/ULUS10224.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Silent Hill Origins | [`ULUS10285`](PPSSPP/ULUS10285.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Silent Hill: Shattered Memories | [`ULUS10450`](PPSSPP/ULUS10450.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Smart Bomb | [`ULUS10016`](PPSSPP/ULUS10016.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Smash Court Tennis 3 | [`ULUS10269`](PPSSPP/ULUS10269.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Snoopy vs. the Red Baron | [`ULUS10189`](PPSSPP/ULUS10189.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| SOCOM: U.S. Navy SEALs - Fireteam Bravo | [`UCUS98615`](PPSSPP/UCUS98615.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| SOCOM: U.S. Navy SEALs - Fireteam Bravo 3 | [`UCUS98716`](PPSSPP/UCUS98716.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Sonic Rivals | [`ULUS10195`](PPSSPP/ULUS10195.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Sonic Rivals 2 | [`ULUS10323`](PPSSPP/ULUS10323.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Soulcalibur: Broken Destiny | [`ULUS10457`](PPSSPP/ULUS10457.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Space Invaders Extreme | [`ULUS10346`](PPSSPP/ULUS10346.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Spectral Souls: Resurrection of the Ethereal Empires | [`ULUS10076`](PPSSPP/ULUS10076.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Spider-Man 3 | [`ULUS10317`](PPSSPP/ULUS10317.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Spider-Man: Web of Shadows - Amazing Allies Edition | [`ULUS10389`](PPSSPP/ULUS10389.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Spiderman 2 [USA] | [`ULUS10015`](PPSSPP/ULUS10015.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Split/Second | [`ULUS10513`](PPSSPP/ULUS10513.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| SSX on Tour | [`ULUS10042`](PPSSPP/ULUS10042.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Star Trek: Tactical Assault | [`ULUS10150`](PPSSPP/ULUS10150.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Star Wars Battlefront: Elite Squadron | [`ULUS10390`](PPSSPP/ULUS10390.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Star Wars Battlefront: Renegade Squadron | [`ULUS10292`](PPSSPP/ULUS10292.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Star Wars: Lethal Alliance | [`ULUS10188`](PPSSPP/ULUS10188.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Star Wars: The Clone Wars - Republic Heroes | [`ULUS10477`](PPSSPP/ULUS10477.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Star Wars: The Force Unleashed | [`ULUS10345`](PPSSPP/ULUS10345.ini) | ✅ | ✅ | ✅ | ✅ | ⚠️ | PPSSPP can freeze this game after a few minutes whenever cheats are enabled, even with no code ticked |
| Stealth + WipEout Pure | [`ULUS10058`](PPSSPP/ULUS10058.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Steambot Chronicles: Battle Tournament | [`ULUS10470`](PPSSPP/ULUS10470.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Steel Horizon | [`ULUS10215`](PPSSPP/ULUS10215.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Street Supremacy | [`ULUS10069`](PPSSPP/ULUS10069.ini) | ✅ | ✅ | ✅ | ✅ |  |  |
| Summon Night 5 | [`ULUS10656`](PPSSPP/ULUS10656.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Super Monkey Ball Adventure | [`ULUS10132`](PPSSPP/ULUS10132.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Surf's Up | [`ULUS10262`](PPSSPP/ULUS10262.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Syphon Filter: Dark Mirror | [`UCUS98641`](PPSSPP/UCUS98641.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Syphon Filter: Logan's Shadow | [`UCUS98606`](PPSSPP/UCUS98606.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Tales of The World Radiany Mythology | [`ULUS10271`](PPSSPP/ULUS10271.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Tales of the World: Radiant Mythology 2 | [`ULJS00175`](PPSSPP/ULJS00175.ini) | ✅ | ✅ | ✅ | ✅ |  |  |
| Tales of the World: Radiant Mythology 3 | [`NPJH50353`](PPSSPP/NPJH50353.ini) | ✅ | ✅ | ✅ | ✅ |  |  |
| Tekken 6 | [`ULUS10466`](PPSSPP/ULUS10466.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Tekken: Dark Resurrection | [`ULUS10139`](PPSSPP/ULUS10139.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Tenchu: Shadow Assassins | [`ULUS10419`](PPSSPP/ULUS10419.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Test Drive Unlimited | [`ULUS10249`](PPSSPP/ULUS10249.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| The 3rd Birthday | [`ULUS10567`](PPSSPP/ULUS10567.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| The Bigs | [`ULUS10284`](PPSSPP/ULUS10284.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| The Bigs 2 | [`ULUS10448`](PPSSPP/ULUS10448.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| The Fast and The Furious | [`ULUS10198`](PPSSPP/ULUS10198.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| The Godfather: Mob Wars | [`ULUS10098`](PPSSPP/ULUS10098.ini) | ✅ | ✅ | ✅ | ✅ | ⚠️ | Only menus were reached in testing |
| The Golden Compass | [`ULUS10315`](PPSSPP/ULUS10315.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| The Hustle: Detroit Streets | [`ULUS10048`](PPSSPP/ULUS10048.ini) | ✅ | ✅ | ✅ | ✅ | ✅ | Restart the game after switching ratio |
| The Legend of Heroes III: Song of the Ocean | [`ULUS10144`](PPSSPP/ULUS10144.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| The Legend of Heroes: Trails in the Sky | [`ULUS10540`](PPSSPP/ULUS10540.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| The Lord of the Rings: Aragorn's Quest | [`ULUS10475`](PPSSPP/ULUS10475.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| The Lord of the Rings: Tactics | [`ULUS10038`](PPSSPP/ULUS10038.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| The Secret Saturdays: Beasts of the 5th Sun | [`ULUS10443`](PPSSPP/ULUS10443.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| The Simpsons Game | [`ULUS10295`](PPSSPP/ULUS10295.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| The Sims 2 | [`ULUS10031`](PPSSPP/ULUS10031.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| The Sims 2: Castaway | [`ULUS10296`](PPSSPP/ULUS10296.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| The Sims 2: Pets | [`ULUS10130`](PPSSPP/ULUS10130.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| The Warriors | [`ULUS10213`](PPSSPP/ULUS10213.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Thrillville | [`ULUS10191`](PPSSPP/ULUS10191.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Thrillville: Off the Rails | [`ULUS10306`](PPSSPP/ULUS10306.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Tiger Woods PGA Tour | [`ULUS10009`](PPSSPP/ULUS10009.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Tiger Woods PGA Tour 06 | [`ULUS10028`](PPSSPP/ULUS10028.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Tiger Woods PGA Tour 07 | [`ULUS10115`](PPSSPP/ULUS10115.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Tiger Woods PGA Tour 08 | [`ULUS10276`](PPSSPP/ULUS10276.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Tiger Woods PGA Tour 09 | [`ULUS10367`](PPSSPP/ULUS10367.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Tiger Woods PGA Tour 10 | [`ULUS10420`](PPSSPP/ULUS10420.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| TMNT | [`ULUS10243`](PPSSPP/ULUS10243.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| TNA Impact! Cross the Line | [`ULUS10436`](PPSSPP/ULUS10436.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Tom Clancy's Ghost Recon: Advanced Warfighter 2 | [`ULUS10237`](PPSSPP/ULUS10237.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Tom Clancy's Ghost Recon: Predator | [`ULUS10445`](PPSSPP/ULUS10445.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Tom Clancy's Rainbow Six: Vegas | [`ULUS10206`](PPSSPP/ULUS10206.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Tony Hawk's Project 8 | [`ULUS10197`](PPSSPP/ULUS10197.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Tony Hawk's Underground 2 Remix | [`ULUS10014`](PPSSPP/ULUS10014.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Toukiden  Kiwami | [`NPJH50878`](PPSSPP/NPJH50878.ini) | ✅ | ✅ | ✅ | ✅ |  |  |
| Transformers: Revenge of the Fallen | [`ULUS10433`](PPSSPP/ULUS10433.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Transformers: The Game | [`ULUS10274`](PPSSPP/ULUS10274.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Traxxpad: Portable Studio | [`ULUS10272`](PPSSPP/ULUS10272.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Twisted Metal: Head-On | [`UCUS98601`](PPSSPP/UCUS98601.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| UEFA Champions League 2006-2007 | [`ULUS10221`](PPSSPP/ULUS10221.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| UFC Undisputed 2010 | [`ULUS10508`](PPSSPP/ULUS10508.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Ultimate Ghosts'n Goblins | [`ULUS10105`](PPSSPP/ULUS10105.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Undead Knights | [`ULUS10453`](PPSSPP/ULUS10453.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Untold Legends: Brotherhood of the Blade | [`ULUS10003`](PPSSPP/ULUS10003.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Untold Legends: The Warrior's Code | [`ULUS10086`](PPSSPP/ULUS10086.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Valhalla Knights | [`ULUS10230`](PPSSPP/ULUS10230.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Valhalla Knights 2 | [`ULUS10366`](PPSSPP/ULUS10366.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Valkyria Chronicles II | [`ULUS10515`](PPSSPP/ULUS10515.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Viewtiful Joe: Red Hot Rumble | [`ULUS10087`](PPSSPP/ULUS10087.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Virtua Tennis 3 | [`ULUS10246`](PPSSPP/ULUS10246.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Virtua Tennis: World Tour | [`ULUS10037`](PPSSPP/ULUS10037.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Warhammer 40,000: Squad Command | [`ULUS10313`](PPSSPP/ULUS10313.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Warriors of the Lost Empire | [`ULUS10309`](PPSSPP/ULUS10309.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| White Knight Chronicles Origins | [`UCES01511`](PPSSPP/UCES01511.ini) | ✅ | ✅ | ✅ | ✅ |  |  |
| Winning Eleven: Pro Evolution Soccer 2007 | [`ULUS10169`](PPSSPP/ULUS10169.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Winx Club: Join the Club | [`ULUS10212`](PPSSPP/ULUS10212.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| WipEout Pulse | [`UCUS98712`](PPSSPP/UCUS98712.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| WipEout Pure | [`UCUS98612`](PPSSPP/UCUS98612.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| World Championship Cards | [`ULUS10226`](PPSSPP/ULUS10226.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| World Championship Poker 2 featuring Howard Lederer | [`ULUS10060`](PPSSPP/ULUS10060.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| World Poker Tour | [`ULUS10079`](PPSSPP/ULUS10079.ini) | ✅ | ✅ | ✅ | ✅ | ✅ | Restart the game after switching ratio |
| World Series of Poker | [`ULUS10047`](PPSSPP/ULUS10047.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| World Series of Poker 2008: Battle for the Bracelets | [`ULUS10321`](PPSSPP/ULUS10321.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| World Series of Poker: Tournament of Champions - 2007 Edition | [`ULUS10162`](PPSSPP/ULUS10162.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| World Tour Soccer | [`UCUS98613`](PPSSPP/UCUS98613.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| World Tour Soccer 06 | [`UCUS98631`](PPSSPP/UCUS98631.ini) | ✅ | ✅ | ✅ | ✅ | ✅ | Restart the game after switching ratio |
| World Tour Soccer: Winning Eleven 9 | [`ULUS10056`](PPSSPP/ULUS10056.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Worms: Open Warfare | [`ULUS10065`](PPSSPP/ULUS10065.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Worms: Open Warfare 2 | [`ULUS10260`](PPSSPP/ULUS10260.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| WRC | [`ULUS10093`](PPSSPP/ULUS10093.ini) | ✅ | ✅ | ✅ | ✅ | ✅ | first code scales camera Y (the aspect), second moves the chase camera; native view is 1.905 so values are T/(480/272) |
| WTF: Work Time Fun | [`ULUS10172`](PPSSPP/ULUS10172.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| WWE All Stars | [`ULUS10544`](PPSSPP/ULUS10544.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| WWE SmackDown vs. Raw 2006 | [`ULUS10050`](PPSSPP/ULUS10050.ini) | ✅ | ✅ | ✅ | ✅ | ✅ | Restart the game after switching ratio |
| WWE SmackDown vs. Raw 2007 | [`ULUS10199`](PPSSPP/ULUS10199.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| WWE SmackDown vs. Raw 2008 | [`ULUS10281`](PPSSPP/ULUS10281.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| WWE SmackDown vs. Raw 2009 | [`ULUS10384`](PPSSPP/ULUS10384.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| WWE SmackDown vs. Raw 2010 | [`ULUS10452`](PPSSPP/ULUS10452.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| WWE SmackDown vs. Raw 2011 | [`ULUS10543`](PPSSPP/ULUS10543.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| X-Men Legends 2: Rise of Apocalypse | [`ULUS10045`](PPSSPP/ULUS10045.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| X-Men Origins: Wolverine | [`ULUS10411`](PPSSPP/ULUS10411.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Xiaolin Showdown | [`ULUS10164`](PPSSPP/ULUS10164.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Ys Seven | [`ULUS10551`](PPSSPP/ULUS10551.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Ys The Ark of Napishtim | [`ULUS10051`](PPSSPP/ULUS10051.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Ys: The Oath in Felgana | [`ULUS10558`](PPSSPP/ULUS10558.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| Z.H.P.: Unlosing Ranger vs. Darkdeath Evilman | [`ULUS10559`](PPSSPP/ULUS10559.ini) | ✅ | ✅ | ✅ | ✅ | ✅ |  |
<!-- games:end -->
