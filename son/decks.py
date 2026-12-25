# Son's decks: the card groups, lands, notes and the DECKS list for the index page.
# Card photos are in son/cards/ and tokens in son/tokens-and-extras/; the .dck files are in son/decks/.
from deckkit import C, land_tile, land_box

creatures = {
 '1 mana': [C('Emergency Phytomedic','emergency-phytomedic.jpg','{G/W}','1/1 that enters prepared: a cheap +1/+1 counter and 1 life'),
            C('Liliana the Faultless','liliana-the-faultless.jpg','{W}','1/1 that gains you 1 life whenever another creature or planeswalker enters')],
 '2 mana': [C('Campus Crier','campus-crier.jpg','{1}{W}','3/1; can later make a Jace planeswalker'),
            C('Marwyn, the Preserver','marwyn-the-preserver.jpg','{1}{G}','3/2 for two; can return lands'),
            C('Sureshot Sower','sureshot-sower.jpg','{1}{G}','3/1 with reach, or discard to kill a flyer'),
            C('Solarium Sentry','solarium-sentry.jpg','{G}{W}','3/3 for two; gains 2 life when an opponent casts a cheap spell'),
            C('Living Library','living-library.jpg','{2}','0/4 blocker; late on, sacrifice it for 6 to shuffle away their best creature')],
 '3 mana': [C('Lyra, Archangel of Dawn','lyra-archangel-of-dawn.jpg','{2}{W}','3/3 flyer that grows every time you gain life, and so do your other Angels'),
            C('Keeper of the Quiet Hour','keeper-of-the-quiet-hour.jpg','{3}','3/2 colourless; makes a Jace planeswalker')],
 '4 mana': [C('Blossom-Blessed Angel','blossom-blessed-angel.jpg','{3}{W}','2/4 flying, vigilance; its prepared spell gains life'),
            C('Jiang Yanggu, Never Alone','jiang-yanggu-never-alone.jpg','{3}{G}','2/2 that makes Mowu, a 3/3 Dog, and untaps your tokens')],
 'X and big': [C('Fblthp, Knows the Way','fblthp-knows-the-way.jpg','{X}{G}{G}','Fetches X basic lands with different names; power equals the land types you have'),
               C('Ruric Thar, Magecrusher','ruric-thar-magecrusher.jpg','{5}{G}{G}','7/7 reach, vigilance, trample; cannot be countered')],
}
spells = {
 'Removal': [C('Prophesied End','prophesied-end.jpg','{1}{W}','Destroy a creature (they draw a card unless it was attacking)'),
             C('Compel Brutality','compel-brutality.jpg','{1}{G}','Your creature deals damage to theirs')],
 'Tricks': [C('Tethermage\'s Advantage','tethermages-advantage.jpg','{G}','+2/+2 and reach, and untap it'),
            C('Ferocity of the Hunt','ferocity-of-the-hunt.jpg','{1}{G}','Flash aura: +1/+0, deathtouch, and it comes back if it dies'),
            C('Predictive Preparations','predictive-preparations.jpg','{1}{W}','Counters on two creatures, with flashback')],
 'Lifegain and value': [C('Something Worth Saving','something-worth-saving.jpg','{1}{G}','Mill four, take a permanent, gain 1 life'),
                        C('Restore with Empathy','restore-with-empathy.jpg','{2}{G}','Return any permanent, gain 4 life'),
                        C('Way of the Mentor','way-of-the-mentor.jpg','{2}{W}','Makes a Jace with 5 loyalty; your life gain adds loyalty to it'),
                        C('Hexhaven Battalion','hexhaven-battalion.jpg','{4}{W}{W}','Three 2/2 Cadets and a Jace; discard for 2 to fetch a basic land')],
}
side = {
 'Sideboard': [C('No Admittance','no-admittance.jpg','{1}{R}','3 damage to anything. Needs a red source, so only if you add a few Mountains (Fblthp and Hexhaven can fetch them).'),
               C('Konstrari Charm','konstrari-charm.jpg','{R}{G}','6 damage to a flyer, or a counters-and-trample trick. Same red problem as No Admittance.'),
               C('Primal Witchstalker','primal-witchstalker.jpg','{1}{B}{G}','2/1 menace that mills four and returns a land. Needs black.'),
               C('Avatar of Burgeoning Echoes','avatar-of-burgeoning-echoes.jpg','{G}{U}','Pumps your planeswalkers and draws; needs blue.')],
}

LANDS_GW = [land_tile('vigorbloom-annex.jpg', 'Vigorbloom Annex', 'Green/white land; enters tapped unless you control a planeswalker'),
            land_box('9 Forest', 'all 9 to add'), land_box('8 Plains', 'all 8 to add')]

NOTE_GW = ('This is every playable green, white and colourless card in the collection, so there is no real choice left: 22 spells and 18 lands, '
           'because only 22 cards fit the two colours. The Jace tokens from Campus Crier, Keeper of the Quiet Hour, Way of the Mentor and Hexhaven Battalion draw and surveil, '
           'and Lyra and Way of the Mentor reward every life you gain. Fblthp can fetch basics, so the 18 lands can still hit seven mana for Ruric Thar. '
           'Living Library is the weakest card; swap it for a splashed No Admittance if you add Mountains.')

# ---- Best and aggro decks (photos of 2026-12-25) ----
b_creatures = {
 '1 mana': [
    C('Liliana the Faultless','liliana-the-faultless.jpg','{W}','1/1: gain 1 life whenever another creature or planeswalker enters'),
    C('Liliana the Faultless','liliana-the-faultless.jpg','{W}','1/1: gain 1 life whenever another creature or planeswalker enters'),
 ],
 '2 mana': [
    C("Ajani's Pridemate",'ajanis-pridemate.jpg','{1}{W}','2/2 that grows every time you gain life', set='fdn'),
    C('Solarium Sentry','solarium-sentry.jpg','{G}{W}','3/3 for two'),
    C('Jennifer Walters','jennifer-walters-foil.jpg','{1}{W}','2/3; no spells from opponents on your turn; can become a 6/6', set='msh'),
    C('Tomik, Orzhov Lawmage','tomik-orzhov-lawmage-foil.jpg','{1}{W}','2/1 flyer; can give a creature with a counter flying'),
    C('Sureshot Sower','sureshot-sower.jpg','{1}{G}','3/1 reach, or discard it to kill a flyer'),
 ],
 '3 mana': [
    C('Lyra, Archangel of Dawn','lyra-archangel-of-dawn.jpg','{2}{W}','3/3 flyer that grows when you gain life'),
    C('Koth of the Homestead','koth-of-the-homestead.jpg','{2}{W}','Each land gains 1 life; each Plains also gives a counter'),
    C('Wary Farmer','wary-farmer.jpg','{1}{G/W}{G/W}','Solid 3/3', set='ecl'),
    C('Keeper of the Quiet Hour','keeper-of-the-quiet-hour.jpg','{3}','3/2 that brings a Jace token'),
 ],
 '4 mana': [
    C('Blossom-Blessed Angel','blossom-blessed-angel.jpg','{3}{W}','2/4 flying, vigilance'),
    C('Blossom-Blessed Angel','blossom-blessed-angel.jpg','{3}{W}','2/4 flying, vigilance'),
    C('Thalia, the Survivor','thalia-the-survivor-foil.jpg','{3}{W}','3/4 lifelink'),
    C('The Vision','the-vision.jpg','{4}','2/5 flying, vigilance', set='msh'),
 ],
}
b_spells = {
 'Removal': [
    C('Go Nuts!','go-nuts.jpg','{G}','A counter, or a fight', set='msh'),
    C('Prophesied End','prophesied-end.jpg','{1}{W}','Destroy a creature'),
    C('Prophesied End','prophesied-end.jpg','{1}{W}','Destroy a creature'),
    C('Compel Brutality','compel-brutality.jpg','{1}{G}','Your creature deals damage to theirs'),
    C('Compel Brutality','compel-brutality.jpg','{1}{G}','Your creature deals damage to theirs'),
    C("Sandbenders' Storm",'sandbenders-storm.jpg','{3}{W}','Destroy a creature with power 4 or more', set='tla'),
    C('Settle the Wreckage','settle-the-wreckage.jpg','{2}{W}{W}','Exile all their attackers', set='hob'),
 ],
 'Value': [
    C('Way of the Mentor','way-of-the-mentor.jpg','{2}{W}','A big Jace; life gain keeps it going'),
 ],
}
b_side = {
 'Sideboard': [
    C('Destined Confrontation','destined-confrontation.jpg','{2}{W}{W}','Board wipe for when you are behind', set='tla'),
    C('Ruric Thar, Magecrusher','ruric-thar-magecrusher.jpg','{5}{G}{G}','Huge finisher for slow games'),
    C("Galion, Elvenking's Butler",'galion-elvenkings-butler.jpg','{2}{G}{G}','Big attacker', set='hob'),
    C('Refute Destiny','refute-destiny-foil.jpg','{1}{W}','Against green or blue decks'),
    C('Sundering Growth','sundering-growth.jpg','{G/W}{G/W}','Against artifacts and enchantments', set='mar'),
 ],
}
LANDS_B = [land_tile('vigorbloom-annex.jpg', 'Vigorbloom Annex', 'Green/white; tapped unless you control a planeswalker'),
    land_tile('overgrown-farmland.jpg', 'Overgrown Farmland', 'Green/white; tapped unless you control two other lands'),
    land_box('8 Plains', 'basic lands'), land_box('7 Forest', 'basic lands')]

NOTE_B = 'The strongest green-white 40. Curve: 3 spells at 1 mana, 9 at 2, 5 at 3, 6 at 4 or more, with 17 lands. Well balanced: cheap blockers early, seven removal spells, then flyers. Weak spot: little extra card draw. Liliana and Lyra are legendary, so only one of each name stays on the battlefield.'

# ---- Red-white best and aggro decks (any number of basic lands) ----
r_creatures = {
 '1 mana': [
    C('Liliana the Faultless','liliana-the-faultless.jpg','{W}','1/1: gain 1 life whenever another creature or planeswalker enters'),
    C('Liliana the Faultless','liliana-the-faultless.jpg','{W}','1/1: gain 1 life whenever another creature or planeswalker enters'),
    C('Marwyn, the Clearcutter','marwyn-the-clearcutter.jpg','{R}','2/1 for one; cashes in a spare land for a card'),
 ],
 '2 mana': [
    C('Tomik, Orzhov Lawmage','tomik-orzhov-lawmage-foil.jpg','{1}{W}','2/1 flyer; can give a creature with a counter flying'),
    C('Jennifer Walters','jennifer-walters-foil.jpg','{1}{W}','2/3; no spells from opponents on your turn; can become a 6/6', set='msh'),
    C('Campus Crier','campus-crier.jpg','{1}{W}','3/1 for two'),
    C('Skilled Battlecarver','skilled-battlecarver.jpg','{1}{R}','2/1 with first strike when attacking'),
    C('Skilled Battlecarver','skilled-battlecarver.jpg','{1}{R}','2/1 with first strike when attacking'),
 ],
 '3 mana': [
    C('Koth, the Geomancer','koth-the-geomancer.jpg','{2}{R}','Every land you play pings the opponent'),
    C('Koth of the Homestead','koth-of-the-homestead.jpg','{2}{W}','Each land gains 1 life; each Plains also gives a counter'),
    C('Lyra, Archangel of Dawn','lyra-archangel-of-dawn.jpg','{2}{W}','3/3 flyer that grows when you gain life'),
    C('Keeper of the Quiet Hour','keeper-of-the-quiet-hour.jpg','{3}','3/2 that brings a Jace token'),
 ],
 '4 mana': [
    C('Blossom-Blessed Angel','blossom-blessed-angel.jpg','{3}{W}','2/4 flying, vigilance'),
    C('Blossom-Blessed Angel','blossom-blessed-angel.jpg','{3}{W}','2/4 flying, vigilance'),
    C('Thalia, the Survivor','thalia-the-survivor-foil.jpg','{3}{W}','3/4 lifelink'),
    C('The Vision','the-vision.jpg','{4}','2/5 flying, vigilance', set='msh'),
 ],
}
r_spells = {
 'Removal': [
    C('No Admittance','no-admittance.jpg','{1}{R}','3 damage to a creature or the opponent'),
    C('No Admittance','no-admittance.jpg','{1}{R}','3 damage to a creature or the opponent'),
    C('Prophesied End','prophesied-end.jpg','{1}{W}','Destroy a creature'),
    C('Prophesied End','prophesied-end.jpg','{1}{W}','Destroy a creature'),
    C('Settle the Wreckage','settle-the-wreckage.jpg','{2}{W}{W}','Exile all their attackers', set='hob'),
 ],
 'Big cards': [
    C('Way of the Warlord','way-of-the-warlord.jpg','{2}{R}','A big Jace that can burn creatures and the opponent'),
    C("Warrior's Blades",'warriors-blades.jpg','{2}{R}{W}','3 damage, 3 life, then equips a creature'),
 ],
}
r_side = {
 'Sideboard': [
    C("Sandbenders' Storm",'sandbenders-storm.jpg','{3}{W}','Destroy a creature with power 4 or more', set='tla'),
    C('Bumi Bash','bumi-bash.jpg','{3}{R}','Damage equal to your lands', set='tla'),
    C('Tetsuko Umezawa, Pursuer','tetsuko-umezawa-pursuer.jpg','{3}{R}','2/4 double strike'),
    C('Destined Confrontation','destined-confrontation.jpg','{2}{W}{W}','Board wipe for when you are behind', set='tla'),
    C('Refute Destiny','refute-destiny-foil.jpg','{1}{W}','Against green or blue decks'),
 ],
}
ra_creatures = {
 '1 mana': [
    C('Marwyn, the Clearcutter','marwyn-the-clearcutter.jpg','{R}','2/1 for one; cashes in a spare land for a card'),
    C('Marwyn, the Clearcutter','marwyn-the-clearcutter.jpg','{R}','2/1 for one; cashes in a spare land for a card'),
    C('Liliana the Faultless','liliana-the-faultless.jpg','{W}','1/1: gain 1 life whenever another creature or planeswalker enters'),
    C('Stingerquill Voxmancer','stingerquill-voxmancer.jpg','{B/R}','1/2 that keeps pinging the opponent'),
 ],
 '2 mana': [
    C('Skilled Battlecarver','skilled-battlecarver.jpg','{1}{R}','2/1 with first strike when attacking'),
    C('Skilled Battlecarver','skilled-battlecarver.jpg','{1}{R}','2/1 with first strike when attacking'),
    C('Skilled Battlecarver','skilled-battlecarver.jpg','{1}{R}','2/1 with first strike when attacking'),
    C('Campus Crier','campus-crier.jpg','{1}{W}','3/1 for two'),
    C('Campus Crier','campus-crier.jpg','{1}{W}','3/1 for two'),
    C('Fencing Ace','fencing-ace.jpg','{1}{W}','Double strike, so every pump counts twice', set='cmm'),
    C('Tomik, Orzhov Lawmage','tomik-orzhov-lawmage-foil.jpg','{1}{W}','2/1 flyer; can give a creature with a counter flying'),
    C('Eardrum Rattler','eardrum-rattler.jpg','{1}{R}','Makes a small attacker unblockable'),
 ],
 '3 mana': [
    C('Koth, the Geomancer','koth-the-geomancer.jpg','{2}{R}','Every land you play pings the opponent'),
    C('Koth, the Geomancer','koth-the-geomancer.jpg','{2}{R}','Every land you play pings the opponent'),
    C('Aven Sunstriker','aven-sunstriker.jpg','{1}{W}{W}','1/1 flyer with double strike; megamorph later', set='dtk'),
 ],
}
ra_spells = {
 'Burn and removal': [
    C('No Admittance','no-admittance.jpg','{1}{R}','3 damage to a creature or the opponent'),
    C('No Admittance','no-admittance.jpg','{1}{R}','3 damage to a creature or the opponent'),
    C('Helicarrier Strike','helicarrier-strike.jpg','{W}','Damage to an attacker or blocker', set='msh'),
    C('Prophesied End','prophesied-end.jpg','{1}{W}','Destroy a creature'),
 ],
 'Pump': [
    C('Blazing Crescendo','blazing-crescendo.jpg','{1}{R}','+3/+1 and an extra card'),
    C('Blazing Crescendo','blazing-crescendo.jpg','{1}{R}','+3/+1 and an extra card'),
    C("Thorin's Last Stand",'thorins-last-stand.jpg','{2}{W}{W}','All your creatures get +2/+1: the finisher', set='hob'),
 ],
 'Big cards': [
    C("Warrior's Blades",'warriors-blades.jpg','{2}{R}{W}','3 damage, 3 life, then equips a creature'),
 ],
}
ra_side = {
 'Sideboard': [
    C('Blazing Crescendo','blazing-crescendo.jpg','{1}{R}','+3/+1 and an extra card'),
    C('Jennifer Walters','jennifer-walters-foil.jpg','{1}{W}','2/3; no spells from opponents on your turn; can become a 6/6', set='msh'),
    C("Ajani's Pridemate",'ajanis-pridemate.jpg','{1}{W}','2/2 that grows every time you gain life', set='fdn'),
    C('Lyra, Archangel of Dawn','lyra-archangel-of-dawn.jpg','{2}{W}','3/3 flyer that grows when you gain life'),
    C('Refute Destiny','refute-destiny-foil.jpg','{1}{W}','Against green or blue decks'),
 ],
}
LANDS_R = [land_box('9 Plains', 'basic lands'), land_box('8 Mountain', 'basic lands')]
LANDS_RA = [land_box('8 Plains', 'basic lands'), land_box('9 Mountain', 'basic lands')]
NOTE_R = "The strongest 40 as I judge it (not yet play-tested): red-white, for burn plus white's flyers. Curve: 3 spells at 1 mana, 9 at 2, 5 at 3, 6 at 4 or more, with 17 lands. Well balanced, with 16 creatures and seven removal or big spells. Weak spot: very big ground creatures can outsize the early drops."
NOTE_RA = 'Attack from turn one and use burn to clear blockers or finish. Curve: 5 spells at 1 mana, 13 at 2, 3 at 3, 2 at 4, with 17 lands; 15 creatures and 8 spells. Weak spot: long games.'

# ---- Best Reality Fracture only deck ----
f_creatures = {
 '1 mana': [
    C('Liliana the Faultless','liliana-the-faultless.jpg','{W}','1/1: gain 1 life whenever another creature or planeswalker enters'),
    C('Liliana the Faultless','liliana-the-faultless.jpg','{W}','1/1: gain 1 life whenever another creature or planeswalker enters'),
    C('Marwyn, the Clearcutter','marwyn-the-clearcutter.jpg','{R}','2/1 for one; cashes in a spare land for a card'),
 ],
 '2 mana': [
    C('Tomik, Orzhov Lawmage','tomik-orzhov-lawmage-foil.jpg','{1}{W}','2/1 flyer; can give a creature with a counter flying'),
    C('Campus Crier','campus-crier.jpg','{1}{W}','3/1 for two'),
    C('Skilled Battlecarver','skilled-battlecarver.jpg','{1}{R}','2/1 with first strike when attacking'),
    C('Skilled Battlecarver','skilled-battlecarver.jpg','{1}{R}','2/1 with first strike when attacking'),
    C('Skilled Battlecarver','skilled-battlecarver.jpg','{1}{R}','2/1 with first strike when attacking'),
 ],
 '3 mana': [
    C('Koth, the Geomancer','koth-the-geomancer.jpg','{2}{R}','Every land you play pings the opponent'),
    C('Koth, the Geomancer','koth-the-geomancer.jpg','{2}{R}','Every land you play pings the opponent'),
    C('Koth of the Homestead','koth-of-the-homestead.jpg','{2}{W}','Each land gains 1 life; each Plains also gives a counter'),
    C('Lyra, Archangel of Dawn','lyra-archangel-of-dawn.jpg','{2}{W}','3/3 flyer that grows when you gain life'),
    C('Keeper of the Quiet Hour','keeper-of-the-quiet-hour.jpg','{3}','3/2 that brings a Jace token'),
 ],
 '4 mana': [
    C('Blossom-Blessed Angel','blossom-blessed-angel.jpg','{3}{W}','2/4 flying, vigilance'),
    C('Blossom-Blessed Angel','blossom-blessed-angel.jpg','{3}{W}','2/4 flying, vigilance'),
    C('Thalia, the Survivor','thalia-the-survivor-foil.jpg','{3}{W}','3/4 lifelink'),
    C('Tetsuko Umezawa, Pursuer','tetsuko-umezawa-pursuer.jpg','{3}{R}','2/4 double strike'),
 ],
}
f_spells = {
 'Removal': [
    C('No Admittance','no-admittance.jpg','{1}{R}','3 damage to a creature or the opponent'),
    C('No Admittance','no-admittance.jpg','{1}{R}','3 damage to a creature or the opponent'),
    C('Prophesied End','prophesied-end.jpg','{1}{W}','Destroy a creature'),
    C('Prophesied End','prophesied-end.jpg','{1}{W}','Destroy a creature'),
 ],
 'Big cards': [
    C('Way of the Warlord','way-of-the-warlord.jpg','{2}{R}','A big Jace that can burn creatures and the opponent'),
    C("Warrior's Blades",'warriors-blades.jpg','{2}{R}{W}','3 damage, 3 life, then equips a creature'),
 ],
}
f_side = {
 'Sideboard': [
    C('Blazing Crescendo','blazing-crescendo.jpg','{1}{R}','+3/+1 and an extra card'),
    C('Eardrum Rattler','eardrum-rattler.jpg','{1}{R}','Makes a small attacker unblockable'),
    C('Campus Crier','campus-crier.jpg','{1}{W}','3/1 for two'),
    C('Keeper of the Quiet Hour','keeper-of-the-quiet-hour.jpg','{3}','3/2 that brings a Jace token'),
    C('Refute Destiny','refute-destiny-foil.jpg','{1}{W}','Against green or blue decks'),
 ],
}
LANDS_F = [land_box('9 Plains', 'basic lands'), land_box('8 Mountain', 'basic lands')]
NOTE_F = 'Reality Fracture cards only (basic lands aside). Curve: 3 spells at 1 mana, 9 at 2, 6 at 3, 5 at 4 or more, with 17 lands. 17 creatures, 4 removal spells, 2 big spells. Weak spot: less removal than the all-sets deck, and no Settle the Wreckage to answer a big attack.'

DECKS = [
 dict(id='best', title='Best Deck (Red-White)', file='best-red-white.dck',
      intro='The very best 40: burn, removal and flyers.',
      data=(r_creatures, r_spells, r_side), lands=LANDS_R, note=NOTE_R),
 dict(id='aggro', title='Aggro (Red-White)', file='aggro-red-white.dck',
      intro='Fast: cheap attackers, burn and pump.',
      data=(ra_creatures, ra_spells, ra_side), lands=LANDS_RA, note=NOTE_RA),
 dict(id='fra', title='Best FRA Only (Red-White)', file='fra-red-white.dck',
      intro='The best 40 using only Reality Fracture cards.',
      data=(f_creatures, f_spells, f_side), lands=LANDS_F, note=NOTE_F),
 dict(id='gw-midrange', title='Green-White Midrange', file='midrange-green-white.dck',
      intro='The green-white option: seven removal spells, sturdy creatures and flyers.',
      data=(b_creatures, b_spells, b_side), lands=LANDS_B, note=NOTE_B),
 dict(id='green-white', title='Green-White Lifegain', file='green-white-lifegain.dck',
      intro='Cheap green bodies and white lifegain, with Lyra and Way of the Mentor turning every point of life into counters and cards.',
      data=(creatures, spells, side), lands=LANDS_GW, note=NOTE_GW),
]
