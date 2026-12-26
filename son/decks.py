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

# ---- Best deck of each other colour pair ----
wu_creatures = {
 '1 mana': [
    C('Liliana the Faultless','liliana-the-faultless.jpg','{W}','1/1: gain 1 life whenever another creature or planeswalker enters'),
    C('Liliana the Faultless','liliana-the-faultless.jpg','{W}','1/1: gain 1 life whenever another creature or planeswalker enters'),
 ],
 '2 mana': [
    C('Cryotheory Adept', 'cryotheory-adept-foil.jpg', '{1}{U}', '2/1 that grows with your spells'),
    C('Cryotheory Adept', 'cryotheory-adept-foil.jpg', '{1}{U}', '2/1 that grows with your spells'),
    C('Forecasting Fortune Teller', 'forecasting-fortune-teller.jpg', '{1}{U}', '1/3 that leaves a Clue for a card later', set='tla'),
    C('Tomik, Orzhov Lawmage','tomik-orzhov-lawmage-foil.jpg','{1}{W}','2/1 flyer; can give a creature with a counter flying'),
    C('Proctor of Potential', 'proctor-of-potential.jpg', '{W}{U}', '3/1 that improves your draws, and can come back'),
    C('Campus Crier','campus-crier.jpg','{1}{W}','3/1 for two'),
    C('Campus Crier','campus-crier.jpg','{1}{W}','3/1 for two'),
 ],
 '3 mana': [
    C('Bard the Bowman', 'bard-the-bowman.jpg', '{1}{W}{U}', '1/3 reach; second card each turn gives a counter', set='hob'),
    C('Divining Duelist', 'divining-duelist.jpg', '{2}{U}', 'Flash 3/2: taps a blocker or loots'),
    C('Divining Duelist', 'divining-duelist.jpg', '{2}{U}', 'Flash 3/2: taps a blocker or loots'),
    C('Lyra, Archangel of Dawn','lyra-archangel-of-dawn.jpg','{2}{W}','3/3 flyer that grows when you gain life'),
    C('Koth of the Homestead','koth-of-the-homestead.jpg','{2}{W}','Each land gains 1 life; each Plains also gives a counter'),
 ],
 '4 mana': [
    C('Blossom-Blessed Angel','blossom-blessed-angel.jpg','{3}{W}','2/4 flying, vigilance'),
    C('Blossom-Blessed Angel','blossom-blessed-angel.jpg','{3}{W}','2/4 flying, vigilance'),
    C('Thalia, the Survivor','thalia-the-survivor-foil.jpg','{3}{W}','3/4 lifelink'),
    C('The Vision','the-vision.jpg','{4}','2/5 flying, vigilance', set='msh'),
 ],
}
wu_spells = {
 '2 mana': [
    C('Prophesied End','prophesied-end.jpg','{1}{W}','Destroy a creature'),
    C('Prophesied End','prophesied-end.jpg','{1}{W}','Destroy a creature'),
 ],
 '3 mana': [
    C('Frozen in Ice', 'frozen-in-ice.jpg', '{2}{U}', 'Locks down their best creature', set='msh'),
    C('Infinite Coursework', 'infinite-coursework.jpg', '{2}{U}', 'Another lock on their best creature'),
 ],
 '4 mana': [
    C('Settle the Wreckage','settle-the-wreckage.jpg','{2}{W}{W}','Exile all their attackers', set='hob'),
 ],
}
LANDS_WU = [land_tile('lake-town.jpg', 'Lake-town', 'Dual land', set='hob'), land_box('10 Plains', 'basic lands'), land_box('6 Island', 'basic lands')]
wb_creatures = {
 '1 mana': [
    C('Liliana the Faultless','liliana-the-faultless.jpg','{W}','1/1: gain 1 life whenever another creature or planeswalker enters'),
    C('Liliana the Faultless','liliana-the-faultless.jpg','{W}','1/1: gain 1 life whenever another creature or planeswalker enters'),
 ],
 '2 mana': [
    C('Edgar, Ancient Bloodlord', 'edgar-ancient-bloodlord-foil.jpg', '{W}{B}', '2/3 that gains life as your others die'),
    C('Liliana the Repentant', 'liliana-the-repentant.jpg', '{1}{B}', '2/2 that fills your graveyard'),
    C('Tomik, Orzhov Lawmage','tomik-orzhov-lawmage-foil.jpg','{1}{W}','2/1 flyer; can give a creature with a counter flying'),
    C('Rank Rat', 'rank-rat-foil.jpg', '{1}{B}', 'Makes the opponent discard'),
 ],
 '3 mana': [
    C('Screeching Soulbreaker', 'screeching-soulbreaker.jpg', '{2}{B}', '1/4 flyer that drains when it attacks'),
    C('Lyra, Archangel of Dawn','lyra-archangel-of-dawn.jpg','{2}{W}','3/3 flyer that grows when you gain life'),
    C('Ninja of the Hand', 'ninja-of-the-hand.jpg', '{2}{B}', '2/2 deathtouch', set='msh'),
 ],
 '4 mana': [
    C('Blossom-Blessed Angel','blossom-blessed-angel.jpg','{3}{W}','2/4 flying, vigilance'),
    C('Blossom-Blessed Angel','blossom-blessed-angel.jpg','{3}{W}','2/4 flying, vigilance'),
    C('Thalia, the Survivor','thalia-the-survivor-foil.jpg','{3}{W}','3/4 lifelink'),
    C('Rampart Hunter', 'rampart-hunter.jpg', '{3}{B}', '3/3 deathtouch with a surprise boost'),
    C('The Vision','the-vision.jpg','{4}','2/5 flying, vigilance', set='msh'),
 ],
}
wb_spells = {
 '2 mana': [
    C('Prophesied End','prophesied-end.jpg','{1}{W}','Destroy a creature'),
    C('Prophesied End','prophesied-end.jpg','{1}{W}','Destroy a creature'),
    C('Terminal Criticism', 'terminal-criticism.jpg', '{1}{B}', 'Destroy a blue or red creature or planeswalker'),
    C('Predictive Preparations', 'predictive-preparations.jpg', '{1}{W}', 'Counters on one or two creatures'),
 ],
 '3 mana': [
    C("Bilbo's Deadly Slice", 'bilbos-deadly-slice.jpg', '{1}{B}{B}', 'Destroy a creature', set='hob'),
    C('Way of the Mentor','way-of-the-mentor.jpg','{2}{W}','A big Jace; life gain keeps it going'),
 ],
 '4 mana': [
    C("Sandbenders' Storm",'sandbenders-storm.jpg','{3}{W}','Destroy a creature with power 4 or more', set='tla'),
    C('Settle the Wreckage','settle-the-wreckage.jpg','{2}{W}{W}','Exile all their attackers', set='hob'),
 ],
 '5 mana': [
    C('Twisted Fates', 'twisted-fates.jpg', '{2}{W}{W}{B}', 'Destroy anything and grow your team'),
 ],
}
LANDS_WB = [land_box('11 Plains', 'basic lands'), land_box('6 Swamp', 'basic lands')]
ub_creatures = {
 '2 mana': [
    C('Rank Rat', 'rank-rat-foil.jpg', '{1}{B}', 'Makes the opponent discard'),
    C('Liliana the Repentant', 'liliana-the-repentant.jpg', '{1}{B}', '2/2 that fills your graveyard'),
    C('Liliana the Repentant', 'liliana-the-repentant.jpg', '{1}{B}', '2/2 that fills your graveyard'),
    C('Cryotheory Adept', 'cryotheory-adept-foil.jpg', '{1}{U}', '2/1 that grows with your spells'),
    C('Cryotheory Adept', 'cryotheory-adept-foil.jpg', '{1}{U}', '2/1 that grows with your spells'),
    C('Paradox Shaper', 'paradox-shaper.jpg', '{1}{U/B}', '1/3 that mills for later'),
 ],
 '3 mana': [
    C('Theorix Metamage', 'theorix-metamage.jpg', '{2}{U/B}', 'Flies once your graveyard is full'),
    C('Divining Duelist', 'divining-duelist.jpg', '{2}{U}', 'Flash 3/2: taps a blocker or loots'),
    C('Divining Duelist', 'divining-duelist.jpg', '{2}{U}', 'Flash 3/2: taps a blocker or loots'),
    C('Screeching Soulbreaker', 'screeching-soulbreaker.jpg', '{2}{B}', '1/4 flyer that drains when it attacks'),
    C('Ninja of the Hand', 'ninja-of-the-hand.jpg', '{2}{B}', '2/2 deathtouch', set='msh'),
 ],
 '4 mana': [
    C('Kang, Temporal Tyrant', 'kang-temporal-tyrant.jpg', '{2}{U}{B}', '3/4 that draws and drains', set='msh'),
    C('Rampart Hunter', 'rampart-hunter.jpg', '{3}{B}', '3/3 deathtouch with a surprise boost'),
    C('Semester Foreseer', 'semester-foreseer.jpg', '{3}{U}', '3/4 that can make a 2/2 token'),
    C('Semester Foreseer', 'semester-foreseer.jpg', '{3}{U}', '3/4 that can make a 2/2 token'),
 ],
}
ub_spells = {
 '2 mana': [
    C('Terminal Criticism', 'terminal-criticism.jpg', '{1}{B}', 'Destroy a blue or red creature or planeswalker'),
    C('Azula Always Lies', 'azula-always-lies.jpg', '{1}{B}', 'Shrink one creature, grow another', set='tla'),
 ],
 '3 mana': [
    C("Bilbo's Deadly Slice", 'bilbos-deadly-slice.jpg', '{1}{B}{B}', 'Destroy a creature', set='hob'),
    C('Frozen in Ice', 'frozen-in-ice.jpg', '{2}{U}', 'Locks down their best creature', set='msh'),
    C('Infinite Coursework', 'infinite-coursework.jpg', '{2}{U}', 'Another lock on their best creature'),
    C('Thirst for Knowledge', 'thirst-for-knowledge.jpg', '{2}{U}', 'Draw three, discard some', set='msh'),
 ],
 '4 mana': [
    C('Recursive Recruitment', 'recursive-recruitment.jpg', '{2}{U}{B}', 'Two 2/2 tokens, and again later'),
 ],
 '5 mana': [
    C('Rise of the Deathbringer', 'rise-of-the-deathbringer.jpg', '{4}{B}', 'Kill small creatures, or draw lots of cards'),
 ],
}
LANDS_UB = [land_tile('theorix-annex.jpg', 'Theorix Annex', 'Dual land'), land_tile('theorix-annex.jpg', 'Theorix Annex', 'Dual land'), land_box('7 Island', 'basic lands'), land_box('8 Swamp', 'basic lands')]
ur_creatures = {
 '1 mana': [
    C('Marwyn, the Clearcutter','marwyn-the-clearcutter.jpg','{R}','2/1 for one; cashes in a spare land for a card'),
    C('Marwyn, the Clearcutter','marwyn-the-clearcutter.jpg','{R}','2/1 for one; cashes in a spare land for a card'),
    C('Stingerquill Voxmancer','stingerquill-voxmancer.jpg','{B/R}','1/2 that keeps pinging the opponent'),
 ],
 '2 mana': [
    C('Skilled Battlecarver','skilled-battlecarver.jpg','{1}{R}','2/1 with first strike when attacking'),
    C('Skilled Battlecarver','skilled-battlecarver.jpg','{1}{R}','2/1 with first strike when attacking'),
    C('Skilled Battlecarver','skilled-battlecarver.jpg','{1}{R}','2/1 with first strike when attacking'),
    C('Cryotheory Adept', 'cryotheory-adept-foil.jpg', '{1}{U}', '2/1 that grows with your spells'),
    C('Cryotheory Adept', 'cryotheory-adept-foil.jpg', '{1}{U}', '2/1 that grows with your spells'),
 ],
 '3 mana': [
    C('Divining Duelist', 'divining-duelist.jpg', '{2}{U}', 'Flash 3/2: taps a blocker or loots'),
    C('Divining Duelist', 'divining-duelist.jpg', '{2}{U}', 'Flash 3/2: taps a blocker or loots'),
    C('Koth, the Geomancer','koth-the-geomancer.jpg','{2}{R}','Every land you play pings the opponent'),
    C('Koth, the Geomancer','koth-the-geomancer.jpg','{2}{R}','Every land you play pings the opponent'),
 ],
 '4 mana': [
    C('Crimson Operative', 'crimson-operative.jpg', '{3}{R}', '3/2 that finds an extra card', set='msh'),
    C('Tetsuko Umezawa, Pursuer','tetsuko-umezawa-pursuer.jpg','{3}{R}','2/4 double strike'),
    C('Semester Foreseer', 'semester-foreseer.jpg', '{3}{U}', '3/4 that can make a 2/2 token'),
 ],
}
ur_spells = {
 '2 mana': [
    C('No Admittance','no-admittance.jpg','{1}{R}','3 damage to a creature or the opponent'),
    C('No Admittance','no-admittance.jpg','{1}{R}','3 damage to a creature or the opponent'),
    C('Blazing Crescendo','blazing-crescendo.jpg','{1}{R}','+3/+1 and an extra card'),
    C('Blazing Crescendo','blazing-crescendo.jpg','{1}{R}','+3/+1 and an extra card'),
    C('Twinned Vision', 'twinned-vision.jpg', '{1}{U/R}', 'Draw a card, then two more later'),
 ],
 '3 mana': [
    C('Way of the Warlord','way-of-the-warlord.jpg','{2}{R}','A big Jace that can burn creatures and the opponent'),
    C('Frozen in Ice', 'frozen-in-ice.jpg', '{2}{U}', 'Locks down their best creature', set='msh'),
 ],
 '4 mana': [
    C('Bumi Bash','bumi-bash.jpg','{3}{R}','Damage equal to your lands', set='tla'),
 ],
}
LANDS_UR = [land_tile('innovative-commons.jpg', 'Innovative Commons', 'Dual land'), land_box('6 Island', 'basic lands'), land_box('10 Mountain', 'basic lands')]
ug_creatures = {
 '2 mana': [
    C('Marwyn, the Preserver','marwyn-the-preserver.jpg','{1}{G}','3/2 for two; can return lands'),
    C('Sureshot Sower','sureshot-sower.jpg','{1}{G}','3/1 reach, or discard it to kill a flyer'),
    C('Sureshot Sower','sureshot-sower.jpg','{1}{G}','3/1 reach, or discard it to kill a flyer'),
    C('Cryotheory Adept', 'cryotheory-adept-foil.jpg', '{1}{U}', '2/1 that grows with your spells'),
    C('Cryotheory Adept', 'cryotheory-adept-foil.jpg', '{1}{U}', '2/1 that grows with your spells'),
    C('Knight of Wundagore', 'knight-of-wundagore.jpg', '{1}{G}', '2/1 trample that grows', set='msh'),
 ],
 '3 mana': [
    C('Divining Duelist', 'divining-duelist.jpg', '{2}{U}', 'Flash 3/2: taps a blocker or loots'),
    C('Divining Duelist', 'divining-duelist.jpg', '{2}{U}', 'Flash 3/2: taps a blocker or loots'),
    C('Inspired Tethermage', 'inspired-tethermage.jpg', '{2}{G}', '3/2 body'),
    C('Keeper of the Quiet Hour','keeper-of-the-quiet-hour.jpg','{3}','3/2 that brings a Jace token'),
 ],
 '4 mana': [
    C("Galion, Elvenking's Butler",'galion-elvenkings-butler.jpg','{2}{G}{G}','Big attacker', set='hob'),
    C('Jiang Yanggu, Never Alone', 'jiang-yanggu-never-alone.jpg', '{3}{G}', '2/2 with a 3/3 dog'),
    C('The Vision','the-vision.jpg','{4}','2/5 flying, vigilance', set='msh'),
    C('Semester Foreseer', 'semester-foreseer.jpg', '{3}{U}', '3/4 that can make a 2/2 token'),
    C('Semester Foreseer', 'semester-foreseer.jpg', '{3}{U}', '3/4 that can make a 2/2 token'),
 ],
 '5 mana': [
    C('Edgar, Moonlit Sovereign', 'edgar-moonlit-sovereign-foil.jpg', '{3}{G}{G}', 'Flash 4/4 that grows'),
 ],
 '7 mana': [
    C('Ruric Thar, Magecrusher','ruric-thar-magecrusher.jpg','{5}{G}{G}','Huge finisher for slow games'),
 ],
}
ug_spells = {
 '1 mana': [
    C('Go Nuts!','go-nuts.jpg','{G}','A counter, or a fight', set='msh'),
    C("Tethermage's Advantage", 'tethermages-advantage.jpg', '{G}', '+2/+2 and reach'),
 ],
 '2 mana': [
    C('Compel Brutality','compel-brutality.jpg','{1}{G}','Your creature deals damage to theirs'),
    C('Compel Brutality','compel-brutality.jpg','{1}{G}','Your creature deals damage to theirs'),
 ],
 '3 mana': [
    C('Frozen in Ice', 'frozen-in-ice.jpg', '{2}{U}', 'Locks down their best creature', set='msh'),
    C('Infinite Coursework', 'infinite-coursework.jpg', '{2}{U}', 'Another lock on their best creature'),
 ],
}
LANDS_UG = [land_tile('transformative-commons.jpg', 'Transformative Commons', 'Dual land'), land_box('6 Island', 'basic lands'), land_box('10 Forest', 'basic lands')]
br_creatures = {
 '1 mana': [
    C('Marwyn, the Clearcutter','marwyn-the-clearcutter.jpg','{R}','2/1 for one; cashes in a spare land for a card'),
    C('Marwyn, the Clearcutter','marwyn-the-clearcutter.jpg','{R}','2/1 for one; cashes in a spare land for a card'),
    C('Stingerquill Voxmancer','stingerquill-voxmancer.jpg','{B/R}','1/2 that keeps pinging the opponent'),
 ],
 '2 mana': [
    C('Skilled Battlecarver','skilled-battlecarver.jpg','{1}{R}','2/1 with first strike when attacking'),
    C('Skilled Battlecarver','skilled-battlecarver.jpg','{1}{R}','2/1 with first strike when attacking'),
    C('Skilled Battlecarver','skilled-battlecarver.jpg','{1}{R}','2/1 with first strike when attacking'),
    C('Liliana the Repentant', 'liliana-the-repentant.jpg', '{1}{B}', '2/2 that fills your graveyard'),
    C('Rank Rat', 'rank-rat-foil.jpg', '{1}{B}', 'Makes the opponent discard'),
    C('Grim Repriser', 'grim-repriser.jpg', '{B}{R}', '2/2 that can come back'),
 ],
 '3 mana': [
    C('Screeching Soulbreaker', 'screeching-soulbreaker.jpg', '{2}{B}', '1/4 flyer that drains when it attacks'),
    C('Koth, the Geomancer','koth-the-geomancer.jpg','{2}{R}','Every land you play pings the opponent'),
    C('Koth, the Geomancer','koth-the-geomancer.jpg','{2}{R}','Every land you play pings the opponent'),
    C('Ninja of the Hand', 'ninja-of-the-hand.jpg', '{2}{B}', '2/2 deathtouch', set='msh'),
 ],
 '4 mana': [
    C('Tetsuko Umezawa, Pursuer','tetsuko-umezawa-pursuer.jpg','{3}{R}','2/4 double strike'),
    C('Heartstring Puller', 'heartstring-puller-foil.jpg', '{3}{R}', '3/1 trample with a 2/2 token'),
 ],
}
br_spells = {
 '2 mana': [
    C('No Admittance','no-admittance.jpg','{1}{R}','3 damage to a creature or the opponent'),
    C('No Admittance','no-admittance.jpg','{1}{R}','3 damage to a creature or the opponent'),
    C('Terminal Criticism', 'terminal-criticism.jpg', '{1}{B}', 'Destroy a blue or red creature or planeswalker'),
    C('Blazing Crescendo','blazing-crescendo.jpg','{1}{R}','+3/+1 and an extra card'),
    C('Blazing Crescendo','blazing-crescendo.jpg','{1}{R}','+3/+1 and an extra card'),
    C('Azula Always Lies', 'azula-always-lies.jpg', '{1}{B}', 'Shrink one creature, grow another', set='tla'),
 ],
 '3 mana': [
    C("Bilbo's Deadly Slice", 'bilbos-deadly-slice.jpg', '{1}{B}{B}', 'Destroy a creature', set='hob'),
    C('Way of the Warlord','way-of-the-warlord.jpg','{2}{R}','A big Jace that can burn creatures and the opponent'),
 ],
}
LANDS_BR = [land_box('6 Swamp', 'basic lands'), land_box('11 Mountain', 'basic lands')]
bg_creatures = {
 '2 mana': [
    C('Marwyn, the Preserver','marwyn-the-preserver.jpg','{1}{G}','3/2 for two; can return lands'),
    C('Sureshot Sower','sureshot-sower.jpg','{1}{G}','3/1 reach, or discard it to kill a flyer'),
    C('Sureshot Sower','sureshot-sower.jpg','{1}{G}','3/1 reach, or discard it to kill a flyer'),
    C('Liliana the Repentant', 'liliana-the-repentant.jpg', '{1}{B}', '2/2 that fills your graveyard'),
    C('Rank Rat', 'rank-rat-foil.jpg', '{1}{B}', 'Makes the opponent discard'),
    C('Knight of Wundagore', 'knight-of-wundagore.jpg', '{1}{G}', '2/1 trample that grows', set='msh'),
 ],
 '3 mana': [
    C('Primal Witchstalker','primal-witchstalker.jpg','{1}{B}{G}','2/1 menace that mills four and returns a land. Needs black.'),
    C('Duskwatch Hunter', 'duskwatch-hunter.jpg', '{2}{B/G}', '3/1 that hands out a counter', set='hob'),
    C('Inspired Tethermage', 'inspired-tethermage.jpg', '{2}{G}', '3/2 body'),
    C('Screeching Soulbreaker', 'screeching-soulbreaker.jpg', '{2}{B}', '1/4 flyer that drains when it attacks'),
    C('Ninja of the Hand', 'ninja-of-the-hand.jpg', '{2}{B}', '2/2 deathtouch', set='msh'),
 ],
 '4 mana': [
    C('Rampart Hunter', 'rampart-hunter.jpg', '{3}{B}', '3/3 deathtouch with a surprise boost'),
    C("Galion, Elvenking's Butler",'galion-elvenkings-butler.jpg','{2}{G}{G}','Big attacker', set='hob'),
    C('Jiang Yanggu, Never Alone', 'jiang-yanggu-never-alone.jpg', '{3}{G}', '2/2 with a 3/3 dog'),
 ],
 '5 mana': [
    C('Edgar, Moonlit Sovereign', 'edgar-moonlit-sovereign-foil.jpg', '{3}{G}{G}', 'Flash 4/4 that grows'),
 ],
}
bg_spells = {
 '1 mana': [
    C('Go Nuts!','go-nuts.jpg','{G}','A counter, or a fight', set='msh'),
 ],
 '2 mana': [
    C('Terminal Criticism', 'terminal-criticism.jpg', '{1}{B}', 'Destroy a blue or red creature or planeswalker'),
    C('Compel Brutality','compel-brutality.jpg','{1}{G}','Your creature deals damage to theirs'),
    C('Compel Brutality','compel-brutality.jpg','{1}{G}','Your creature deals damage to theirs'),
    C('Ferocity of the Hunt','ferocity-of-the-hunt.jpg','{1}{G}','Flash aura: +1/+0, deathtouch, and it comes back if it dies'),
    C('Ferocity of the Hunt','ferocity-of-the-hunt.jpg','{1}{G}','Flash aura: +1/+0, deathtouch, and it comes back if it dies'),
 ],
 '3 mana': [
    C("Bilbo's Deadly Slice", 'bilbos-deadly-slice.jpg', '{1}{B}{B}', 'Destroy a creature', set='hob'),
    C('Reverent Howl', 'reverent-howl.jpg', '{2}{B}', 'Two cards, or +2/+2 and lifelink', set='hob'),
 ],
}
LANDS_BG = [land_box('7 Swamp', 'basic lands'), land_box('10 Forest', 'basic lands')]
rg_creatures = {
 '1 mana': [
    C('Marwyn, the Clearcutter','marwyn-the-clearcutter.jpg','{R}','2/1 for one; cashes in a spare land for a card'),
 ],
 '2 mana': [
    C('Marwyn, the Preserver','marwyn-the-preserver.jpg','{1}{G}','3/2 for two; can return lands'),
    C('Sureshot Sower','sureshot-sower.jpg','{1}{G}','3/1 reach, or discard it to kill a flyer'),
    C('Sureshot Sower','sureshot-sower.jpg','{1}{G}','3/1 reach, or discard it to kill a flyer'),
    C('Skilled Battlecarver','skilled-battlecarver.jpg','{1}{R}','2/1 with first strike when attacking'),
    C('Skilled Battlecarver','skilled-battlecarver.jpg','{1}{R}','2/1 with first strike when attacking'),
    C('Skilled Battlecarver','skilled-battlecarver.jpg','{1}{R}','2/1 with first strike when attacking'),
    C('Knight of Wundagore', 'knight-of-wundagore.jpg', '{1}{G}', '2/1 trample that grows', set='msh'),
 ],
 '3 mana': [
    C('Tenured Tethermage', 'tenured-tethermage.jpg', '{1}{R}{G}', 'Turns a spare land into growth'),
    C('Duskwatch Hunter', 'duskwatch-hunter.jpg', '{2}{B/G}', '3/1 that hands out a counter', set='hob'),
    C('Koth, the Geomancer','koth-the-geomancer.jpg','{2}{R}','Every land you play pings the opponent'),
    C('Koth, the Geomancer','koth-the-geomancer.jpg','{2}{R}','Every land you play pings the opponent'),
    C('Inspired Tethermage', 'inspired-tethermage.jpg', '{2}{G}', '3/2 body'),
 ],
 '4 mana': [
    C("Galion, Elvenking's Butler",'galion-elvenkings-butler.jpg','{2}{G}{G}','Big attacker', set='hob'),
    C('Jiang Yanggu, Never Alone', 'jiang-yanggu-never-alone.jpg', '{3}{G}', '2/2 with a 3/3 dog'),
    C('Tetsuko Umezawa, Pursuer','tetsuko-umezawa-pursuer.jpg','{3}{R}','2/4 double strike'),
 ],
 '5 mana': [
    C('Hulk, Gamma Goliath', 'hulk-gamma-goliath.jpg', '{3}{R}{G}', '6/5 reach and trample', set='msh'),
 ],
}
rg_spells = {
 '2 mana': [
    C('No Admittance','no-admittance.jpg','{1}{R}','3 damage to a creature or the opponent'),
    C('No Admittance','no-admittance.jpg','{1}{R}','3 damage to a creature or the opponent'),
    C('Compel Brutality','compel-brutality.jpg','{1}{G}','Your creature deals damage to theirs'),
    C('Compel Brutality','compel-brutality.jpg','{1}{G}','Your creature deals damage to theirs'),
    C('Konstrari Charm','konstrari-charm.jpg','{R}{G}','6 damage to a flyer, or a counters-and-trample trick. Same red problem as No Admittance.'),
 ],
 '3 mana': [
    C('Way of the Warlord','way-of-the-warlord.jpg','{2}{R}','A big Jace that can burn creatures and the opponent'),
 ],
}
LANDS_RG = [land_tile('rockfall-vale.jpg', 'Rockfall Vale', 'Dual land'), land_box('8 Mountain', 'basic lands'), land_box('8 Forest', 'basic lands')]

# ---- Green-White Midrange v2: tuned against Dad's Black-Green v5 ----
_out = {'Wary Farmer', 'Go Nuts!'}
_in = {'Refute Destiny', 'Destined Confrontation'}
b2_creatures = {g: [c for c in cards if c['name'] not in _out] for g, cards in b_creatures.items()}
b2_spells = {g: [c for c in cards if c['name'] not in _out] for g, cards in b_spells.items()}
b2_spells['Removal'] += [c for c in b_side['Sideboard'] if c['name'] in _in]
b2_side = {'Sideboard': [c for c in b_side['Sideboard'] if c['name'] not in _in]
    + [c for g in (b_creatures, b_spells) for cards in g.values() for c in cards if c['name'] in _out]}
NOTE_B2 = "Changes from Green-White: Wary Farmer and Go Nuts! come out; Refute Destiny and Destined Confrontation come in from the sideboard. Curve: 2 spells at 1 mana, 10 at 2, 4 at 3, 7 at 4 or more, with 17 lands. Balance: heavier on answers and lighter at three mana. Refute Destiny only hits green or blue, so swap it back for Go Nuts! against other decks. Not yet play-tested."

# ---- Dream decks: cards not in the collection (asked for on 2026-12-26) ----
df_creatures = {
 'Creatures': [
    *[C('Liliana the Faultless', 'not-owned.jpg', '{W}', 'Gains life as your creatures and planeswalkers arrive', set='fra')]*2,
    *[C('Enlightened Confidant', 'not-owned.jpg', '{1}{W}', 'Lifelink; turns life gain into cards', set='fra')]*4,
    *[C('Master of Barbs', 'not-owned.jpg', '{1}{R}', 'Menace; pumps your team on non-combat damage', set='fra')]*4,
 ],
}
df_spells = {
 'Spells': [
    *[C('Ajani Resolute', 'not-owned.jpg', '{1}{W}', 'Grows on life gain; makes Cat Soldiers', set='fra')]*4,
    *[C('No Admittance', 'not-owned.jpg', '{1}{R}', '3 damage to clear the way or finish', set='fra')]*3,
    *[C('Chandra, Torch of Defiance', 'not-owned.jpg', '{2}{R}{R}', 'Cards, mana, removal and damage', set='fra')]*4,
    *[C('Ajani Unrelenting', 'not-owned.jpg', '{4}{R}{R}', 'Sweeps everything except your tokens', set='fra')]*2,
 ],
}
da_creatures = {
 'Creatures': [
    *[C("Thassa's Oracle", 'not-owned.jpg', '{U}{U}', 'Wins when your library is empty', set='thb')]*2,
    *[C('Blightsteel Colossus', 'not-owned.jpg', '{12}', 'Tinker it in; one hit wins', set='mbs')]*1,
 ],
}
da_spells = {
 'Fast mana': [
    *[C('Black Lotus', 'not-owned.jpg', '{0}', 'Three mana for free', set='lea')]*1,
    *[C('Mox Sapphire', 'not-owned.jpg', '{0}', 'Free blue mana', set='lea')]*1,
    *[C('Mox Jet', 'not-owned.jpg', '{0}', 'Free black mana', set='lea')]*1,
    *[C('Mox Pearl', 'not-owned.jpg', '{0}', 'Free mana', set='lea')]*1,
    *[C('Mox Ruby', 'not-owned.jpg', '{0}', 'Free mana', set='lea')]*1,
    *[C('Mox Emerald', 'not-owned.jpg', '{0}', 'Free mana', set='lea')]*1,
    *[C('Sol Ring', 'not-owned.jpg', '{1}', 'Two mana a turn', set='lea')]*1,
    *[C('Mana Crypt', 'not-owned.jpg', '{0}', 'Two free mana a turn', set='2xm')]*1,
    *[C('Mana Vault', 'not-owned.jpg', '{1}', 'Burst of three mana', set='lea')]*1,
 ],
 'Cards and tutors': [
    *[C('Ancestral Recall', 'not-owned.jpg', '{U}', 'Draw three', set='lea')]*1,
    *[C('Time Walk', 'not-owned.jpg', '{1}{U}', 'Extra turn', set='lea')]*1,
    *[C('Timetwister', 'not-owned.jpg', '{2}{U}', 'Fresh seven cards', set='lea')]*1,
    *[C('Brainstorm', 'not-owned.jpg', '{U}', 'Sorts your hand', set='ice')]*1,
    *[C('Ponder', 'not-owned.jpg', '{U}', 'Finds the next piece', set='lrw')]*1,
    *[C('Preordain', 'not-owned.jpg', '{U}', 'Finds the next piece', set='m11')]*1,
    *[C('Demonic Tutor', 'not-owned.jpg', '{1}{B}', 'Fetch any card', set='lea')]*1,
    *[C('Vampiric Tutor', 'not-owned.jpg', '{B}', 'Fetch any card to the top', set='vis')]*1,
    *[C('Mystical Tutor', 'not-owned.jpg', '{U}', 'Fetch an instant or sorcery', set='mir')]*1,
    *[C("Yawgmoth's Will", 'not-owned.jpg', '{2}{B}', 'Replay your graveyard', set='usg')]*1,
 ],
 'Win and protect': [
    *[C('Demonic Consultation', 'not-owned.jpg', '{B}', "Empties your library for Thassa's Oracle", set='ice')]*1,
    *[C('Tinker', 'not-owned.jpg', '{2}{U}', 'Turns a Mox into Blightsteel Colossus', set='ulg')]*1,
    *[C('Time Vault', 'not-owned.jpg', '{2}', 'With Voltaic Key: endless turns', set='lea')]*1,
    *[C('Voltaic Key', 'not-owned.jpg', '{1}', 'Untaps Time Vault', set='usg')]*1,
    *[C('Force of Will', 'not-owned.jpg', '{3}{U}{U}', 'Stops their answer, even with no mana', set='all')]*4,
 ],
}
LANDS_DF = [land_box('9 Plains', 'basic lands'), land_box('8 Mountain', 'basic lands')]
LANDS_DA = [
    *[land_tile('not-owned.jpg', 'Underground Sea', '', set='lea')]*4,
    *[land_tile('not-owned.jpg', 'Polluted Delta', '', set='ons')]*4,
    *[land_tile('not-owned.jpg', 'Tolarian Academy', '', set='usg')]*1,
    *[land_tile('not-owned.jpg', 'Island', '', set='lea')]*1,
]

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
 dict(id='gw-midrange', title='Green-White', file='midrange-green-white.dck',
      intro='The green-white option: seven removal spells, sturdy creatures and flyers.',
      data=(b_creatures, b_spells, b_side), lands=LANDS_B, note=NOTE_B),
 dict(id='gw-midrange-v2', title='Green-White v2', file='midrange-green-white-v2.dck',
      intro="Green-White with more answers to big creatures, for playing Dad's Black-Green v5.",
      data=(b2_creatures, b2_spells, b2_side), lands=LANDS_B, note=NOTE_B2),
 dict(id='dream-fra', title='Dream: Reality Fracture', file='dream-fra.dck', dream=True,
      intro='The strongest Reality Fracture 40 as I judge it, ignoring what is in the collection.',
      data=(df_creatures, df_spells, {}), lands=LANDS_DF, note='Cards not owned. Red-white. Curve: 2 spells at 1 mana, 15 at 2, 4 at 4, 2 at 6, with 17 lands. Not play-tested.'),
 dict(id='dream-any', title='Dream: Any Magic card', file='dream-any.dck', dream=True,
      intro='The most powerful 40 I can build from all of Magic, using the Vintage restricted list.',
      data=(da_creatures, da_spells, {}), lands=LANDS_DA, note="Cards not owned. Wins with Thassa's Oracle and Demonic Consultation, Time Vault and Voltaic Key, or Tinker into Blightsteel Colossus. One copy of each restricted card. Not play-tested."),
 dict(id='wu', title='White-Blue', file='white-blue.dck',
      intro='Flyers, with two lock-down auras.',
      data=(wu_creatures, wu_spells, {}), lands=LANDS_WU, note='Curve: 2 spells at 1 mana, 9 at 2, 7 at 3, 5 at 4 or more, with 17 lands. 18 creatures. Weak spot: few big ground creatures; wins in the air.'),
 dict(id='wb', title='White-Black', file='white-black.dck',
      intro='Removal first, then flyers.',
      data=(wb_creatures, wb_spells, {}), lands=LANDS_WB, note='Curve: 2 spells at 1 mana, 8 at 2, 5 at 3, 8 at 4 or more, with 17 lands. 14 creatures. Weak spot: the most removal of any pair, but Twisted Fates and Settle are expensive to hold up.'),
 dict(id='ub', title='Blue-Black', file='blue-black.dck',
      intro='A slower control deck.',
      data=(ub_creatures, ub_spells, {}), lands=LANDS_UB, note='Curve: 0 spells at 1 mana, 8 at 2, 9 at 3, 6 at 4 or more, with 17 lands. 15 creatures. Weak spot: good card draw, but slow to win.'),
 dict(id='ur', title='Blue-Red', file='blue-red.dck',
      intro='Cheap creatures, burn and tricks.',
      data=(ur_creatures, ur_spells, {}), lands=LANDS_UR, note='Curve: 3 spells at 1 mana, 10 at 2, 6 at 3, 4 at 4 or more, with 17 lands. 15 creatures. Weak spot: small creatures that struggle against big ones.'),
 dict(id='ug', title='Blue-Green', file='blue-green.dck',
      intro='Bigger creatures and card draw.',
      data=(ug_creatures, ug_spells, {}), lands=LANDS_UG, note='Curve: 2 spells at 1 mana, 8 at 2, 6 at 3, 7 at 4 or more, with 17 lands. 17 creatures. Weak spot: removal depends on having a creature.'),
 dict(id='br', title='Black-Red', file='black-red.dck',
      intro='Burn, removal and pressure.',
      data=(br_creatures, br_spells, {}), lands=LANDS_BR, note='Curve: 3 spells at 1 mana, 12 at 2, 6 at 3, 2 at 4 or more, with 17 lands. 15 creatures. Weak spot: few flyers.'),
 dict(id='bg', title='Black-Green', file='black-green.dck',
      intro='Deathtouch creatures and removal.',
      data=(bg_creatures, bg_spells, {}), lands=LANDS_BG, note='Curve: 1 spells at 1 mana, 11 at 2, 7 at 3, 4 at 4 or more, with 17 lands. 15 creatures. Weak spot: weak against flyers.'),
 dict(id='rg', title='Red-Green', file='red-green.dck',
      intro='The biggest attackers.',
      data=(rg_creatures, rg_spells, {}), lands=LANDS_RG, note='Curve: 1 spells at 1 mana, 12 at 2, 6 at 3, 4 at 4 or more, with 17 lands. 17 creatures. Weak spot: little card draw.'),
 dict(id='green-white', title='Green-White Lifegain', file='green-white-lifegain.dck',
      intro='Cheap green bodies and white lifegain, with Lyra and Way of the Mentor turning every point of life into counters and cards.',
      data=(creatures, spells, side), lands=LANDS_GW, note=NOTE_GW),
]
