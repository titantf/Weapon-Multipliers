# Changelog

## 2 January 2027: bleed, heads, stomps and healing from fire

x1000 safe and pure, plugin version 1.7.6. These changes need plugin code, as no stat of TF2 makes them ([#4](../../issues/4)). They come from the same suggestions list as the rework of 18 December.

| Weapon | What | Before | After |
| --- | --- | --- | --- |
| Boston Basher, Three-Rune Blade, Southern Hospitality, Tribalman's Shiv, Flying Guillotine, Wrap Assassin | Bleed damage per tick | 4 | 40 |
| Eyelander, Headtaker, Nessie's Nine Iron, Festive Eyelander | Health of each head, up to 4 heads | 15 | 5,000, so 20,000 in all |
| The same swords with the Ali Baba's Wee Booties or the Bootlegger | Health of each head | 15 | 15 |
| Thermal Thruster | Stomp damage | 1x | 10x, as with the Mantreads |
| Darwin's Danger Shield | Fire from an enemy | No damage | Heals, up to 1.5 times your health |
| Detonator, Scorch Shot | Your own flare explosion | Hurts or kills you | Full overheal, and it still throws you |
| Amputator | Taunt healing | 25 a second | 2,500 a second more |
| Crit-a-Cola | Damage on top of the mini-crits | 1x | 1.5x |
| Phlogistinator | Damage that fills Mmmph | 300 | 900 |

- **Heads**: the first head counts as the 5,000 health that the sword has from the start.
- **Bleed**: every weapon with a long bleed now bleeds at once. TF2 held the first tick back until the map was as old as the bleed is long, so 5,000 seconds in the list did nothing for 83 minutes. Your own bleed after a miss with the Boston Basher or the Three-Rune Blade stays at 4 damage and ends after 5 seconds.
- **Flare Gun, Manmelter**: no change. Their flares do not explode and never hurt the Pyro who fired them, so there is nothing to turn into health.
- **MvM**: a server that loads an `mvm` list keeps the old Crit-a-Cola and Phlogistinator, as those are balanced against robots.

## 1 January 2027: copies of a weapon have the values of the weapon

x1000 safe and pure. Some copies missed a value that the other copies of the same weapon have (titantf/titan#6810, titantf/titan#6812).

| Weapon | Stat | Before | After |
| --- | --- | --- | --- |
| Sapper (unique) | Sapper damage | 31.6 | 316 |
| 13 painted Flame Throwers, Nostromo Napalmer, Rainblower | Airblast pushes up | 1 | 1000 |
| Genuine Flying Guillotine | Time between shots | 1 | 0.1 |

## 1 January 2027: the Bazaar Bargain is a Sniper Rifle too

x1000 safe and pure. The Bazaar Bargain had no entry, so it reloaded and fired like the plain TF2 rifle and ran out of ammo after 25 shots. Now it has the values of the stock Sniper Rifle (titantf/titan#6374).

| Weapon | Stat | Before | x1000 safe | x1000 pure |
| --- | --- | --- | --- | --- |
| Bazaar Bargain | Reload time | 1 | 0.5 | -9 |
| Bazaar Bargain | Time between shots | 1 | 0.5 | -9 |
| Bazaar Bargain | Ammo | 1 | 1000 | 1000 |

## 29 December 2026: the Übersaw says 100% ÜberCharge

x1000 safe and pure. A charge holds at most 100%, so one hit still fills it. Only the number in the weapon text changes (titantf/titan#5090).

| Weapon | Stat | Before | After |
| --- | --- | --- | --- |
| Übersaw, Festive Übersaw | ÜberCharge on hit | 250100% | 100% |

## 28 December 2026: the Vaccinator's fire resistance is the right way round

All four modes. Fire had its two values swapped: the big resistance while healing and the small one during the charge. Now it works like bullets and blasts (titantf/titan#4085).

| Weapon | Stat | x100, x1000 safe | x1000 pure | x-1 |
| --- | --- | --- | --- | --- |
| Vaccinator | Fire resistance while healing | 76 to 11 | 850 to 11 | 8.5 to 1 |
| Vaccinator | Fire resistance during the charge | 11 to 76 | 11 to 850 | 1 to 8.5 |

## 27 December 2026: the Eureka Effect builds again

x100, x1000 safe and x1000 pure. Both stats are multipliers. Below 0 a hit with the wrench took a building apart instead of building it, and metal from packs and dispensers was taken away (titantf/titan#2901). The new values are the ones x-1 already has.

| Weapon | Stat | Before | After |
| --- | --- | --- | --- |
| Eureka Effect | Construction rate | -6 | 0.3 |
| Eureka Effect | Metal from pickups and dispensers | -6 | 0.5 |

## 26 December 2026: no more freeze at the MvM upgrade station

x1000 safe and pure. A player's game draws one box in the Mann vs. Machine upgrade station for each step up to a weapon's value, also far over the upgrade's limit. The recharge of -61999 on Bonk! and Crit-a-Cola made about 413,000 boxes, which very likely froze the game of a Scout who carried one (titantf/titan#2073). The new values act the same in play.

| Weapon | Stat | Before | After |
| --- | --- | --- | --- |
| Bonk!, Crit-a-Cola | Recharge time | -61999 | 0.0001 |
| Mad Milk, Mutated Milk, Flying Guillotine | Recharge time | -899 | 0.0001 |
| Kritzkrieg | ÜberCharge rate | 3500x | 500x |
| Quick-Fix | ÜberCharge rate | 1510x | 500x |
| Natascha | Health on hit | 30,000 | 20,000 |

## 18 December 2026: community weapon rework

Weapon changes from the community suggestions list ([Suggestions](Suggestions) and [Weapon-Strength.md](Weapon-Strength.md), by Jun, Lecubon and davidturner122). Issue [#3](../../issues/3).

Everything here is a config stat from TF2's own `items_game.txt`. No plugin code changed. Stock values were checked against the game files and the TF2 source code. Parts that need plugin code are listed at the end and tracked in [#4](../../issues/4).

x-1 flips every stat, so upsides become downsides. It gets the fixes, the reverts and the Pain Train swap below, not the buffs.

Columns are the stat value in each mode. "pure" is rebuilt from "safe" by `tools/make_pure.py`, and every reworked line is tagged `[keep]` so pure uses the same value. A dash means no change in that mode.

### Scout

| Weapon | Change | x100 | x1000 | x-1 |
| --- | --- | --- | --- | --- |
| Pistol and its reskins (Scout and Engineer) | Fire rate (lower is faster) | 0.5 | 0.25 | — |
| | Reserve ammo | 4x | 10x | — |
| Crit-a-Cola | No longer marked for death after attacking | ✓ | ✓ | — |
| Boston Basher, Three-Rune Blade | Hit damage | 2x | 3x | — |
| | Swing speed, same as the bat (lower is faster) | 0.4 | 0.4 | — |
| Flying Guillotine | Hit damage | 2x | 3x | — |
| Pretty Boy's Pocket Pistol | Reserve ammo | 4x | 10x | — |
| Unarmed Combat | Swing speed (lower is faster) | 0.4 | 0.4 | — |

- **Bleed**: TF2 deals a fixed 4 damage per bleed tick and no stat scales it, so the buff went on the hit. The Basher and Three-Rune Blade stay at 3x because a miss hits you for half the damage, and more would kill a Scout on a miss.
- **Crit-a-Cola** (a "maybe"): a drink cannot add damage to other weapons through stats. The chosen version removes its downside instead.
- **Wrap Assassin**: unchanged. Its ornament has a 1000x blast radius with no damage on purpose, so any damage would reach the whole map.

### Soldier

| Weapon | Change | x100 | x1000 | x-1 |
| --- | --- | --- | --- | --- |
| Liberty Launcher | Rocket speed | 31x → 3x | 10x (pure 301x) → 3x | 4x → 3x |
| Cow Mangler 5000 | Afterburn | 30x → 170x | 300x → 1700x | — |
| Reserve Shooter | Damage | 11x | 26x | — |
| Righteous Bison, Pomson 6000 | Damage | 6x | 26x | — |
| | Projectile speed | 2.5x | 2.5x | — |
| | Ignores resistances | ✓ | ✓ | — |
| | Recharge time | 0.25x | 0.25x | — |
| Equalizer | Damage | 6x → 9x | 510x → 780x | — |
| Panic Attack | Fire rate (lower is faster) | 0.2 | 0.2 | — |
| | Reload time | 0.1x | 0.1x | — |

- **Liberty Launcher**: the engine caps any object's speed at 3500 units a second per axis. Faster rockets get cut on one axis and veer off. 3x is 3300, just under the cap, so the rockets fly straight again.
- **Cow Mangler**: about 6800 afterburn per tick, inside the suggested 6000 to 7500.
- **Bison and Pomson** (a "maybe"): the chosen version takes all four parts. 2.5x projectile speed stays under the engine cap.
- **Equalizer**: 780x makes one full-health hit (25,350) kill a Demoman with boots (about 25,175 health).
- **Panic Attack**: safe keeps 6x pellets to stay under the entity limit. Pure keeps its 501x pellets.

### Pyro

| Weapon | Change | x100 | x1000 | x-1 |
| --- | --- | --- | --- | --- |
| Backburner | Damage, so crits from behind hit hard | 6x | 26x | — |
| Phlogistinator | Buff duration back to normal | ✓ | ✓ | ✓ |
| Manmelter | Fire rate (lower is faster) | 0.5 | 0.25 | — |

- **Backburner**: TF2 has no stat for crit damage only, so the damage stat raises every hit. Crits from behind still do 3x on top.
- **Phlogistinator** (a "maybe"): the bar fills from damage dealt and no stat slows it. More damage would fill it faster, the opposite of the suggestion, so the chosen version only reverts the buff duration.
- **Flare Gun** self-overheal: needs plugin code, see [#4](../../issues/4).
- **Thermal Thruster**: unchanged. It already stomps like the Mantreads, with the same game formula. The Mantreads' damage stat does not change stomps either.

### Demoman

| Weapon | Change | x100 | x1000 | x-1 |
| --- | --- | --- | --- | --- |
| Eyelander, Headtaker, Nessie's Nine Iron, Festive Eyelander | Max health (the old penalty is gone) | +500 | +5000 | — |
| | Health on kill, up to the overheal cap | +500 | +5000 | — |
| Ullapool Caber | Explosion damage | 40x | 400x | — |
| | Swing time | 10 s | 10 s | — |
| | Move speed while equipped | −25% | −25% | — |
| | Blast damage to yourself | 2x | 2x | — |
| Pain Train | Bullet weakness becomes weakness to all damage | 11x | 101x | 2x |

- **Swords**: TF2 gives a fixed 15 health per head. The chosen version gives a flat +5000 and +5000 on each kill. Per-head health and the boots rule need plugin code, see [#4](../../issues/4).
- **Caber**: 400x the 75 blast is 30,000 at point-blank, enough for a boots Demoman, and the doubled self damage takes the user down too. It keeps its fire immunity. The slowdown applies while it is equipped, so the fire immunity stays on at all times.

### Heavy

| Weapon | Change | x100 | x1000 | x-1 |
| --- | --- | --- | --- | --- |
| Huo-Long Heater | Ammo drain while spun up back to stock | 400 → 4 | 4000 → 4 | — |
| Tomislav | Spin-up and spread capped at perfect | — | pure −99 → 0 | — |
| | Damage, matching its slower fire | 21x | 201x | — |
| Killing Gloves of Boxing | Damage | 42x | 390x | — |
| Fists, Apoco-Fists | Knockback | 10x less | 10x less | — |
| | Damage | 2x | 11x | — |
| | Swing speed (lower is faster) | 0.4 | 0.4 | — |

- **KGB**: 390x the 65 base is 25,350, one hit for a boots Demoman. x100 uses 42x for the x100 boots Demoman.
- **Fists**: knockback is cut, not removed, because the list also called it fun.

### Engineer

| Weapon | Change | x100 | x1000 | x-1 |
| --- | --- | --- | --- | --- |
| Frontier Justice | Damage, same as the x100 and safe shotguns | 11x | 3x | — |
| Pomson 6000 | Same as the Bison above | | | |
| Southern Hospitality | Hit damage | 2x | 3x | — |
| | Swing speed, same as the wrench (lower is faster) | 0.25 | 0.25 | — |
| Widowmaker | Metal per shot | — | 3000 → 30 | — |
| Wrench and its reskins | Swing speed (lower is faster) | −1 → 0.25 | −19 → 0.25 | — |
| Jag | Swing speed | — | pure −74 → 0.25 | — |

### Medic

| Weapon | Change | x100 | x1000 | x-1 |
| --- | --- | --- | --- | --- |
| Amputator | Health regen while active | 300 → 600 | 3000 → 6000 | — |
| Vaccinator | Melee immunity removed | — | ✓ | — |

- **Amputator**: no stat changes the taunt's heal rate, see [#4](../../issues/4).

### Sniper

| Weapon | Change | x100 | x1000 | x-1 |
| --- | --- | --- | --- | --- |
| Tribalman's Shiv | Damage penalty removed | ✓ | ✓ | — |
| | Hit damage | 2x | 3x | — |

- **Darwin's Danger Shield**: unchanged. x1000 already blocks all fire and afterburn. Real healing from fire is not possible with stats, because the game drops negative damage. See [#4](../../issues/4).

### Spy

No change, as the list asked.

### From titan.tf's live x1000

The x1000 safe config now matches what the titan.tf servers ran, plus the rework:

- Stock melee reskins (Frying Pan, Saxxy, Conscientious Objector, Freedom Staff, Bat Outta Hell, Memory Maker, Ham Shank, Golden Frying Pan, Necro Smasher, Crossing Guard, Prinny Machete): slower and harder hitting, 0.32 s swing and 8x damage.
- Soda Popper: 3x damage.

### Fixes

- Memory Maker had the Freedom Staff's item id (880) in every mode, so one of the two blocks was ignored. It now uses its own id, 954.
- x100 and x-1: the Widowmaker's sentry damage stat was misspelled, so the game never applied it.
- x-1: the Blutsauger's health regen had a stray tab inside its name, so the game never applied it.
- x1000: the shovel's vertical swing value had 8 characters and the plugin reads at most 7. It is now −999999.

### Needs plugin code

Done on 2 January 2027, see the top ([#4](../../issues/4)): bleed damage per tick, Wrap Assassin bleed, per-head sword health and the boots rule, Flare Gun self-overheal, Darwin's fire healing, Phlogistinator charge rate, stomp damage, Crit-a-Cola extra damage and the Amputator taunt heal rate.
