# Dad's decks: the card groups, lands, notes and the DECKS list for the index page.
# Card photos are in dad/cards/ and tokens in dad/tokens-and-extras/; the .dck files are in dad/decks/.
import copy
from deckkit import C, land_tile, land_box

creatures = {
 '1 mana': [C('Emergency Phytomedic','emergency-phytomedic.jpg','{G/W}','Enters prepared: a cheap +1/+1 counter and 1 life')],
 '2 mana': [C('Carnivorous Cultivator','carnivorous-cultivator.jpg','{1}{G}','Deathtouch 2/3 that gets lands back'),
            C('Marwyn, the Preserver','marwyn-the-preserver.jpg','{1}{G}','3/2 for two; can return lands'),
            C('Sureshot Sower','sureshot-sower.jpg','{1}{G}','Reach, or discard to kill a flyer'),
            C('Konstrari Improviser','konstrari-improviser.jpg','{1}{R/G}','Hybrid, so green pays for it; makes a Heartwood')],
 '3 mana': [C('Greenhouse Propagator','greenhouse-propagator.jpg','{2}{G}','Mana creature that gains life'),
            C('Budding Insurgent','budding-insurgent.jpg','{2}{G}','3/3 vigilance; can destroy an artifact or enchantment'),
            C('Tinybones, Pocket Nuisance','tinybones-pocket-nuisance.jpg','{2}{B}','Makes the opponent discard'),
            C('Theoretical Necromancer','theoretical-necromancer.jpg','{2}{B}','4/1; later returns a creature from the graveyard')],
 '4 mana': [C('Rampart Hunter','rampart-hunter.jpg','{3}{B}','Deathtouch 3/3 with a combat trick'),
            C('Teyo, Diamondblade Mage','teyo-diamondblade-mage.jpg','{3}{B}','Flash 3/1; gives deathtouch'),
            C('Titanbones, Towering Heart','titanbones-towering-heart.jpg','{3}{G}','Grows whenever you gain life')],
 '5 mana': [C('Hungering Puppetbeast','hungering-puppetbeast.jpg','{3}{G}{G}','5/5 that makes a Heartwood token'),
            C('Wrecking Gecko','wrecking-gecko.jpg','{4}{G}','5/5 with ward 2; {6}{G}{G}: +4/+4 and trample'),
            C('Hapatra, the Desert Fang','hapatra-the-desert-fang.jpg','{2}{B}{B}{G}','Shrinks an opposing creature')],
 '6+ mana': [C('Apex Witchstalker','apex-witchstalker.jpg','{4}{B}{B}','6/4 menace; gains life; can fetch a basic land'),
             C('Ruric Thar, Magecrusher','ruric-thar-magecrusher.jpg','{5}{G}{G}','7/7 reach, vigilance, trample')],
}
spells = {
 'Removal': [C('Silence the Echo','silence-the-echo.jpg','{1}{B}','Destroy a creature or planeswalker; also sacrifice a creature or planeswalker, or pay {3} more'),
             C('Compel Brutality','compel-brutality.jpg','{1}{G}','Your creature deals damage to theirs'),
             C('Extended Absence','extended-absence-foil.jpg','{3}{B}','Exile a creature (foil copy)'),
             C('Extended Absence','extended-absence-non-foil.jpg','{3}{B}','Exile a creature (non-foil copy)')],
 'Value': [C('Restore with Empathy','restore-with-empathy.jpg','{2}{G}','Return any permanent, gain 4 life'),
           C('Bestial Incursion','bestial-incursion.jpg','{3}{G}','4/4 trampler, with flashback')],
}
side = {
 'Sideboard': [C('Solve for Disappointment','solve-for-disappointment.jpg','{1}{B}','Bring in against slow decks, or ones built around a bomb or planeswalker, to take it out of their hand. Swap for Emergency Phytomedic.'),
               C('Cast Away Doubt','cast-away-doubt.jpg','{2}{B}','Bring in against slow decks when you are not racing, because it hurts you too (2 damage each). Swap for Restore with Empathy.'),
               C('Puppet Crafting','puppet-crafting.jpg','{1}{G}','Bring in against slow decks that let you set up a Heartwood token (from Konstrari Improviser or Hungering Puppetbeast) to turn into a 5/5. Swap for Budding Insurgent.'),
               C('Yargle, Glutton of Urborg','yargle-glutton-of-urborg.jpg','{4}{B}','Bring in against decks with little removal and few 3-power creatures, where a 9/3 for five dominates. Swap for Greenhouse Propagator (that is the Eddy deck).')],
 'Also considered': [C('Loot, the Anomaly','loot-the-anomaly.jpg','{2}{B}','Printed -2/4; plays as a 2/4 attacker'),
                     C('Stingerquill Voxmancer','stingerquill-voxmancer.jpg','{R/B}','Hybrid one-drop that pings the opponent'),
                     C('Eye of Jace','eye-of-jace.jpg','{1}','Colourless; needs a full graveyard')],
}

def make_eddy():
    cr, sp, sd = copy.deepcopy(creatures), copy.deepcopy(spells), copy.deepcopy(side)
    prop = [c for c in cr['3 mana'] if c['name'] == 'Greenhouse Propagator'][0]
    cr['3 mana'].remove(prop)
    yar = [c for c in sd['Sideboard'] if c['name'].startswith('Yargle')][0]
    sd['Sideboard'].remove(yar)
    yar['note'] = '9/3 with no abilities'
    cr['5 mana'].append(yar)
    prop['note'] = 'Bring in against fast decks, or when your hand is clogged with five-drops, for early mana and life. Swap for Yargle (that is the Black-Green deck).'
    sd['Sideboard'].insert(0, prop)
    return cr, sp, sd

LANDS_BG = [land_tile('forest-foil-full-art.jpg', 'Forest (foil)', 'The one basic land I have so far', official=False),
            land_box('10 Forest', '1 owned, 9 to add'), land_box('7 Swamp', 'all 7 to add')]
LANDS_WU = [land_tile('plains.jpg', 'Plains', 'One of my two Plains', official=False),
            land_tile('plains-full-art.jpg', 'Plains (full-art)', 'The other Plains I have', official=False),
            land_box('9 Plains', '2 owned, 7 to add'), land_box('8 Island', 'all 8 to add')]

wu_creatures = {
 '2 mana': [C('Fatehold Chronologist','fatehold-chronologist.jpg','{1}{W/U}','1/2 flyer; its prepared spell makes a 2/2 and surveils'),
            C('Campus Crier','campus-crier.jpg','{1}{W}','3/1; can later make a Jace planeswalker'),
            C('Tomik, Orzhov Lawmage','tomik-orzhov-lawmage-foil.jpg','{1}{W}','2/1 flyer (foil copy)'),
            C('Tomik, Orzhov Lawmage','tomik-orzhov-lawmage-non-foil.jpg','{1}{W}','2/1 flyer (non-foil copy)'),
            C('Surveillance Phantasm','surveillance-phantasm.jpg','{1}{U}','2/3 flyer; attacks once you surveil'),
            C('Teyo, Lightshield Expert','teyo-lightshield-expert.jpg','{1}{W}','Flash; protects a permanent from removal')],
 '3 mana': [C('Rescue Girl, First Responder','rescue-girl-first-responder.jpg','{2}{W}','1/3 flyer that can rebuy enter effects'),
            C('Graft Surgeon','graft-surgeon.jpg','{2}{W}','2/2 that passes its counters on when it dies'),
            C('Divining Duelist','divining-duelist-non-foil.jpg','{2}{U}','Flash 3/2; taps a blocker or loots')],
 '4 mana': [C('Semester Foreseer','semester-foreseer-non-foil.jpg','{3}{U}','3/4 that surveils and makes a 2/2'),
            C('Blossom-Blessed Angel','blossom-blessed-angel.jpg','{3}{W}','2/4 flying, vigilance'),
            C('Desperate Futurescribe','desperate-futurescribe.jpg','{2}{W}{U}','3/4 flyer that buffs a creature each combat')],
 '5 mana': [C('Saheeli, Consul of Oversight','saheeli-consul-of-oversight.jpg','{3}{W}{W}','4/4 flyer; makes Thopters when you surveil'),
            C('Undulating Witness','undulating-witness.jpg','{4}{U}','3/5 flyer; can fetch a basic land'),
            C('Fateshaper Aspirant','fateshaper-aspirant.jpg','{4}{W}','3/4 that rebuys a legendary card or protects a creature')],
 '6 mana': [C('Ruric Thar, Biomagus','ruric-thar-biomagus.jpg','{4}{U}{U}','4/6 flying, prowess; draws when targeted')],
}
wu_spells = {
 'Removal': [C('Memory Trap','memory-trap.jpg','{2}{W}','Exile a nonland permanent while it stays out (foil)'),
             C('Gideon\'s Memorial','gideons-memorial.jpg','{1}{W}','Boosts tokens; discard it for 4 damage to an attacker or blocker')],
 'Value': [C('Way of the Mind Sculptor','way-of-the-mind-sculptor.jpg','{4}{U}','Makes a Jace that surveils and draws (foil)'),
           C('Sphinx\'s Approach','sphinxs-approach.jpg','{1}{U}{U}','Instant: draw two cards'),
           C('Predictive Preparations','predictive-preparations.jpg','{1}{W}','Counters on two creatures, with flashback'),
           C('Unsummon','unsummon.jpg','{U}','Cheap tempo trick'),
           C('Eye of Jace','eye-of-jace.jpg','{1}','Surveils every turn')],
}
wu_side = {
 'Sideboard': [C('Refute Destiny','refute-destiny.jpg','{1}{W}','Bring in against decks full of green or blue creatures. Swap for Unsummon.'),
               C('Precise Redaction','precise-redaction.jpg','{1}{U}','Bring in against white or black decks that lean on spells such as removal; keep two mana open. Swap for Eye of Jace.'),
               C('Generous Revival','generous-revival.jpg','{2}{W}','Bring in against removal-heavy decks in long games; it rebuys any creature costing 3 or less. Swap for Predictive Preparations.'),
               C('Afterthought Sentry','afterthought-sentry.jpg','{2}','Bring in if your colours are awkward, or against decks that reuse their graveyard (it exiles a card when it attacks). Swap for Graft Surgeon.')],
}
NOTE_WU = ('Undulating Witness can fetch a basic land. If your opponents have lots of green or blue creatures, '
           'bring in Refute Destiny. Samut, Tyrant of Naktamun and Emergency Phytomedic are the next cuts to consider.')
NOTE_BG = ('Apex Witchstalker can fetch a basic land with basic landcycling ({2}), which helps if the mana goes wrong.'
        'For a more consistent version, play 11 Forest and 6 Swamp and swap Hapatra and Apex Witchstalker '
        'for Loot, the Anomaly and Stingerquill Voxmancer.')
LANDS_WR = [land_tile('dedicated-commons.jpg', 'Dedicated Commons', 'Red/white land; enters tapped unless you control a planeswalker'),
            land_tile('plains.jpg', 'Plains', 'One of my two Plains', official=False),
            land_tile('plains-full-art.jpg', 'Plains (full-art)', 'The other Plains I have', official=False),
            land_tile('mountain-full-art.jpg', 'Mountain (full-art)', 'The one Mountain I have so far', official=False),
            land_box('9 Plains', '2 owned, 7 to add'), land_box('7 Mountain', '1 owned, 6 to add'), land_box('1 Dedicated Commons', 'owned')]

wr_creatures = {
 '1 mana': [C('Stingerquill Voxmancer','stingerquill-voxmancer.jpg','{R/B}','Hybrid, so red pays for it; pings the opponent each turn'),
            C('Marwyn, the Clearcutter','marwyn-the-clearcutter.jpg','{R}','2/1 for one; a legend, so it makes Wrath of the Bloodmane cheaper')],
 '2 mana': [C('Campus Crier','campus-crier.jpg','{1}{W}','3/1; can later make a Jace planeswalker'),
            C('Tomik, Orzhov Lawmage','tomik-orzhov-lawmage-foil.jpg','{1}{W}','2/1 flyer; a legend (foil copy)'),
            C('Fatehold Chronologist','fatehold-chronologist.jpg','{1}{W/U}','Hybrid, so white pays for it; 1/2 flyer whose prepared spell makes a 2/2 and surveils'),
            C('Teyo, Lightshield Expert','teyo-lightshield-expert.jpg','{1}{W}','Flash; protects a creature from removal and grows it')],
 '3 mana': [C('Rescue Girl, First Responder','rescue-girl-first-responder.jpg','{2}{W}','1/3 flyer that can rebuy enter effects'),
            C('Graft Surgeon','graft-surgeon.jpg','{2}{W}','2/2 that passes its counters on when it dies'),
            C('Hallway Heckler','hallway-heckler.jpg','{2}{R}','2/3 that loots every turn'),
            C('Pyre Rhymer','pyre-rhymer.jpg','{1}{R}{R}','3/3 with prowess; the double red is the hardest cost in the deck')],
 '4 mana': [C('Heartstring Puller','heartstring-puller-foil.jpg','{3}{R}','Trample, and makes a 2/2 Cadet (foil copy)'),
            C('Heartstring Puller','heartstring-puller-non-foil.jpg','{3}{R}','Trample, and makes a 2/2 Cadet (non-foil copy)'),
            C('Blossom-Blessed Angel','blossom-blessed-angel.jpg','{3}{W}','2/4 flying, vigilance')],
 '5 mana': [C('Saheeli, Consul of Oversight','saheeli-consul-of-oversight.jpg','{3}{W}{W}','4/4 flyer; makes Thopters when you surveil'),
            C('Fateshaper Aspirant','fateshaper-aspirant.jpg','{4}{W}','3/4 that rebuys a legendary card or protects a creature')],
}
wr_spells = {
 'Removal': [C('No Admittance','no-admittance.jpg','{1}{R}','3 damage to any target; adds to your Jace'),
             C('Wrath of the Bloodmane','wrath-of-the-bloodmane.jpg','{2}{R}','4 damage; one cheaper with a legend (Marwyn, Tomik, Teyo, Rescue Girl, Saheeli)'),
             C('Memory Trap','memory-trap.jpg','{2}{W}','Exile a nonland permanent while it stays out (foil)'),
             C('Gideon\'s Memorial','gideons-memorial.jpg','{1}{W}','Boosts your tokens; discard it for 4 damage to an attacker or blocker')],
 'Tricks and value': [C('Charge the Sanctum','charge-the-sanctum-non-foil.jpg','{2}{R/W}','Hybrid; team pump, or a +1/+1 counter with first strike'),
                      C('Blazing Crescendo','blazing-crescendo.jpg','{1}{R}','+3/+1 and you may play the top card of your library'),
                      C('Predictive Preparations','predictive-preparations.jpg','{1}{W}','Counters on two creatures, with flashback'),
                      C('Generous Revival','generous-revival.jpg','{2}{W}','Brings back a cheap creature, with flashback')],
}
wr_side = {
 'Sideboard': [C('Refute Destiny','refute-destiny.jpg','{1}{W}','Bring in against decks full of green or blue creatures. Swap for Predictive Preparations.'),
               C('Tomik, Orzhov Lawmage','tomik-orzhov-lawmage-non-foil.jpg','{1}{W}','Bring in against decks with no flyers or reach, for more cheap evasion (only one Tomik can stay in play). Swap for Stingerquill Voxmancer.'),
               C('Artifist Acumen','artifist-acumen.jpg','{R}','Bring in against decks with lots of ground blockers, where first strike for your team wins combat. Swap for Blazing Crescendo.'),
               C('Afterthought Sentry','afterthought-sentry.jpg','{2}','Bring in if the red is not showing up (it costs only colourless), or against graveyard decks. Swap for Pyre Rhymer.')],
}
NOTE_WR = ('This is the strongest 40 I can make from the cards left after the black-green deck, so it shares its white cards with the White-Blue Flyers deck: build one at a time. '
           'Pyre Rhymer needs two red sources and there are only 8, so cut it for Afterthought Sentry if the red does not show up. '
           'Bring in Refute Destiny against green or blue creatures. Dedicated Commons enters untapped once you have a Jace from Campus Crier or No Admittance.')
bg2_creatures = {
 '2 mana': [C('Carnivorous Cultivator','carnivorous-cultivator.jpg','{1}{G}','Deathtouch 2/3 that gets lands back'),
            C('Marwyn, the Preserver','marwyn-the-preserver.jpg','{1}{G}','3/2 for two; can return lands'),
            C('Sureshot Sower','sureshot-sower.jpg','{1}{G}','Reach, or discard to kill a flyer'),
            C('Konstrari Improviser','konstrari-improviser.jpg','{1}{R/G}','Hybrid, so green pays for it; makes a Heartwood'),
            C('Afterthought Sentry','afterthought-sentry.jpg','{2}','Colourless 2/2; pay {2} to give it flying, so it can block or attack over flyers')],
 '3 mana': [C('Greenhouse Propagator','greenhouse-propagator.jpg','{2}{G}','Mana creature that gains life'),
            C('Budding Insurgent','budding-insurgent.jpg','{2}{G}','3/3 vigilance; can destroy an artifact or enchantment'),
            C('Theoretical Necromancer','theoretical-necromancer.jpg','{2}{B}','4/1; later returns a creature from the graveyard'),
            C('Loot, the Anomaly','loot-the-anomaly.jpg','{2}{B}','Printed -2/4; plays as a sturdy 2/4')],
 '4 mana': [C('Rampart Hunter','rampart-hunter.jpg','{3}{B}','Deathtouch 3/3 with a combat trick'),
            C('Teyo, Diamondblade Mage','teyo-diamondblade-mage.jpg','{3}{B}','Flash 3/1; gives deathtouch'),
            C('Titanbones, Towering Heart','titanbones-towering-heart.jpg','{3}{G}','Grows whenever you gain life')],
 '5 mana': [C('Hungering Puppetbeast','hungering-puppetbeast.jpg','{3}{G}{G}','5/5 that makes a Heartwood token'),
            C('Wrecking Gecko','wrecking-gecko.jpg','{4}{G}','5/5 with ward 2; {6}{G}{G}: +4/+4 and trample')],
 '6+ mana': [C('Apex Witchstalker','apex-witchstalker.jpg','{4}{B}{B}','6/4 menace; gains life; can fetch a basic land'),
             C('Ruric Thar, Magecrusher','ruric-thar-magecrusher.jpg','{5}{G}{G}','7/7 reach, vigilance, trample')],
}
bg2_spells = {
 'Removal': [C('Silence the Echo','silence-the-echo.jpg','{1}{B}','Destroy a creature or planeswalker; also sacrifice a creature or planeswalker, or pay {3} more'),
             C('Compel Brutality','compel-brutality.jpg','{1}{G}','Your creature deals damage to theirs'),
             C('Extended Absence','extended-absence-foil.jpg','{3}{B}','Exile a creature (foil copy)'),
             C('Extended Absence','extended-absence-non-foil.jpg','{3}{B}','Exile a creature (non-foil copy)')],
 'Value': [C('Bestial Incursion','bestial-incursion.jpg','{3}{G}','4/4 trampler, with flashback'),
           C('Murmuring Volume','murmuring-volume.jpg','{3}','Taps for any colour, so it fixes black and ramps you; {2}, tap, discard a card: draw a card'),
           C('Cast Away Doubt','cast-away-doubt.jpg','{2}{B}','Draw two cards; 2 damage to each player, which your lifegain absorbs')],
}
bg2_side = {
 'Sideboard': [C('Emergency Phytomedic','emergency-phytomedic.jpg','{G/W}','Bring in against fast decks, for a cheap early play that gains 1 life. Swap for Afterthought Sentry.'),
               C('Restore with Empathy','restore-with-empathy.jpg','{2}{G}','Bring in against removal-heavy decks in long games, to rebuy your best permanent and gain 4 life. Swap for Cast Away Doubt.'),
               C('Hapatra, the Desert Fang','hapatra-the-desert-fang.jpg','{2}{B}{B}{G}','Bring in against decks built around one big creature, in longer games when a high-cost card is in your graveyard (the counters equal its mana value). It needs two black, so it is harder to cast. Swap for Loot, the Anomaly.'),
               C('Solve for Disappointment','solve-for-disappointment.jpg','{1}{B}','Bring in against slow decks, or ones built around a bomb or planeswalker, to take it out of their hand. Swap for Marwyn, the Preserver.'),
               C('Puppet Crafting','puppet-crafting.jpg','{1}{G}','Bring in against slow decks that let you set up a Heartwood token (from Konstrari Improviser or Hungering Puppetbeast) to turn into a 5/5. Swap for Budding Insurgent.'),
               C('Yargle, Glutton of Urborg','yargle-glutton-of-urborg.jpg','{4}{B}','Bring in against decks with little removal and few 3-power creatures, where a 9/3 for five dominates. Swap for Greenhouse Propagator.')],
 'Also considered': [C('Tinybones, Pocket Nuisance','tinybones-pocket-nuisance.jpg','{2}{B}','Makes the opponent discard, but it is only a 2/1 for three'),
                     C('Stingerquill Voxmancer','stingerquill-voxmancer.jpg','{R/B}','Hybrid one-drop that pings the opponent'),
                     C('Eye of Jace','eye-of-jace.jpg','{1}','Colourless; needs a full graveyard')],
}
NOTE_BG2 = ('Murmuring Volume taps for any colour, so it is an extra black source and gets you to five mana a turn early. '
            'Apex Witchstalker can fetch a Swamp with basic landcycling ({2}) if black is missing. '
            'With Hapatra out, Apex is the only card needing two black. If black still stalls, try 9 Forest and 8 Swamp, but green then gets less reliable. '
            'This deck uses Afterthought Sentry, which is also in the White-Red sideboard, so build one of them at a time.')
bg3_creatures = {
 '2 mana': [C('Carnivorous Cultivator','carnivorous-cultivator.jpg','{1}{G}','Deathtouch 2/3 that gets lands back'),
            C('Marwyn, the Preserver','marwyn-the-preserver.jpg','{1}{G}','3/2 for two; can return lands'),
            C('Sureshot Sower','sureshot-sower.jpg','{1}{G}','Reach, or discard to kill a flyer'),
            C('Yoshimaru, Scrappy Stray','yoshimaru-scrappy-stray.jpg','{1}{G}','New. 1/1 for two; when it enters, another creature of yours fights one of theirs (removal on a body)')],
 '3 mana': [C('Greenhouse Propagator','greenhouse-propagator.jpg','{2}{G}','Mana creature that gains life'),
            C('Budding Insurgent','budding-insurgent.jpg','{2}{G}','3/3 vigilance; can destroy an artifact or enchantment'),
            C('Theoretical Necromancer','theoretical-necromancer.jpg','{2}{B}','4/1; later returns a creature from the graveyard')],
 '4 mana': [C('Rampart Hunter','rampart-hunter.jpg','{3}{B}','Deathtouch 3/3 with a combat trick'),
            C('Teyo, Diamondblade Mage','teyo-diamondblade-mage.jpg','{3}{B}','Flash 3/1; gives deathtouch'),
            C('Titanbones, Towering Heart','titanbones-towering-heart.jpg','{3}{G}','Grows whenever you gain life'),
            C('Jiang Yanggu, Never Alone','jiang-yanggu-never-alone.jpg','{3}{G}','New. 2/2 that makes Mowu, a legendary 3/3 Dog token, and untaps your tokens each end step (Heartwood tokens too)')],
 '5 mana': [C('Hungering Puppetbeast','hungering-puppetbeast.jpg','{3}{G}{G}','5/5 that makes a Heartwood token'),
            C('Wrecking Gecko','wrecking-gecko.jpg','{4}{G}','5/5 with ward 2; {6}{G}{G}: +4/+4 and trample'),
            C('Edgar, Moonlit Sovereign','edgar-moonlit-sovereign.jpg','{3}{G}{G}','New. Flash 4/4; gets two +1/+1 counters at your end step if you cast no spell that turn')],
 '6+ mana': [C('Apex Witchstalker','apex-witchstalker.jpg','{4}{B}{B}','6/4 menace; gains life; can fetch a basic land'),
             C('Ruric Thar, Magecrusher','ruric-thar-magecrusher.jpg','{5}{G}{G}','7/7 reach, vigilance, trample')],
}
bg3_spells = {
 'Removal': [C('Last Gasp','last-gasp.jpg','{1}{B}','New. Instant: target creature gets -3/-3 until end of turn'),
             C('Silence the Echo','silence-the-echo.jpg','{1}{B}','Destroy a creature or planeswalker; also sacrifice a creature or planeswalker, or pay {3} more'),
             C('Compel Brutality','compel-brutality.jpg','{1}{G}','Your creature deals damage to theirs'),
             C('Extended Absence','extended-absence-foil.jpg','{3}{B}','Exile a creature (foil copy)'),
             C('Extended Absence','extended-absence-non-foil.jpg','{3}{B}','Exile a creature (non-foil copy)')],
 'Value': [C('Bestial Incursion','bestial-incursion.jpg','{3}{G}','4/4 trampler, with flashback'),
           C('Murmuring Volume','murmuring-volume.jpg','{3}','Taps for any colour, so it fixes black and ramps you; {2}, tap, discard a card: draw a card')],
}
bg3_side = {
 'Sideboard': [C('Konstrari Improviser','konstrari-improviser.jpg','{1}{R/G}','Bring in against fast decks, for another two-drop that makes a Heartwood. Swap for Sureshot Sower.'),
               C('Cast Away Doubt','cast-away-doubt.jpg','{2}{B}','Bring in against slow decks when you are not racing, because it hurts you too (2 damage each). Swap for Murmuring Volume.'),
               C('Restore with Empathy','restore-with-empathy.jpg','{2}{G}','Bring in against removal-heavy decks in long games, to rebuy your best permanent and gain 4 life. Swap for Bestial Incursion.'),
               C('Hapatra, the Desert Fang','hapatra-the-desert-fang.jpg','{2}{B}{B}{G}','Bring in against decks built around one big creature, in longer games when a high-cost card is in your graveyard. It needs two black, so it is harder to cast. Swap for Theoretical Necromancer.'),
               C('Solve for Disappointment','solve-for-disappointment.jpg','{1}{B}','Bring in against slow decks, or ones built around a bomb or planeswalker, to take it out of their hand. Swap for Marwyn, the Preserver.'),
               C('Puppet Crafting','puppet-crafting.jpg','{1}{G}','Bring in against slow decks that let you set up a Heartwood token (from Hungering Puppetbeast or Konstrari Improviser) to turn into a 5/5. Swap for Budding Insurgent.'),
               C('Yargle, Glutton of Urborg','yargle-glutton-of-urborg.jpg','{4}{B}','Bring in against decks with little removal and few 3-power creatures, where a 9/3 for five dominates. Swap for Greenhouse Propagator.')],
 'Also considered': [C('Loot, the Anomaly','loot-the-anomaly.jpg','{2}{B}','Printed -2/4; plays as a sturdy 2/4, but is the weakest three-drop'),
                     C('Emergency Phytomedic','emergency-phytomedic.jpg','{G/W}','Cheap early play that gains 1 life'),
                     C('Afterthought Sentry','afterthought-sentry.jpg','{2}','Colourless 2/2; pay {2} to give it flying')],
}
NOTE_BG3 = ('The four new cards all fit black-green. Last Gasp is cheap instant removal, Yoshimaru turns any creature into a removal spell, and Jiang Yanggu and Edgar add a 5-power four-drop and a flash 4/4 that grows. '
            'To make room, Konstrari Improviser, Afterthought Sentry, Loot, the Anomaly and Cast Away Doubt come out. Fight and Compel Brutality work best with deathtouch creatures (Cultivator, Rampart Hunter, Teyo). '
            'Apex Witchstalker can fetch a Swamp with basic landcycling ({2}) if black is missing. Unlike v2, this deck no longer uses Afterthought Sentry, so it does not clash with the White-Red sideboard. '
            'If black stalls, try 9 Forest and 8 Swamp, though green then gets less reliable.')
LANDS_BG4 = [land_tile('forest-foil-full-art.jpg', 'Forest (foil)', 'The one basic land I have so far', official=False),
             land_box('9 Forest', '1 owned, 8 to add'), land_box('8 Swamp', 'all 8 to add')]
bg4_creatures = copy.deepcopy(bg3_creatures)
bg4_creatures['4 mana'] = [c for c in bg4_creatures['4 mana'] if c['name'] != 'Teyo, Diamondblade Mage']
bg4_creatures['3 mana'].append(C('Inspired Tethermage','inspired-tethermage.jpg','{2}{G}','A plain 3/2 for three here (its counters need a planeswalker), but it fills a thin spot in the curve'))
bg4_creatures['6+ mana'].append(C('Vinelasher Adept','vinelasher-adept-foil.jpg','{4}{G}{G}','Reach; puts three +1/+1 counters on a creature (itself makes a 5/7). Or cycle it for {2} to fetch any basic land'))
bg4_spells = {'Removal': bg3_spells['Removal'], 'Value': [bg3_spells['Value'][0]]}
bg4_side = {
 'Sideboard': [C('Murmuring Volume','murmuring-volume.jpg','{3}','Bring in if black mana keeps stalling or you want to hit five mana early. Taps for any colour. Swap for Vinelasher Adept.'),
               C('Rampart Hunter','rampart-hunter-copy-2.jpg','{3}{B}','Second copy. Bring in against fast ground decks for another deathtouch blocker. Swap for Theoretical Necromancer.'),
               C('Konstrari Improviser','konstrari-improviser.jpg','{1}{R/G}','Bring in against fast decks, for another two-drop that makes a Heartwood. Swap for Sureshot Sower.'),
               C('Cast Away Doubt','cast-away-doubt.jpg','{2}{B}','Bring in against slow decks when you are not racing, because it hurts you too (2 damage each). Swap for Inspired Tethermage.'),
               C('Teyo, Diamondblade Mage','teyo-diamondblade-mage.jpg','{3}{B}','Flash 3/1 that gives a creature deathtouch. Bring in against decks with a big creature you can ambush, or to pair with Compel Brutality. Swap for Inspired Tethermage.'),
               C('Restore with Empathy','restore-with-empathy.jpg','{2}{G}','Bring in against removal-heavy decks in long games, to rebuy your best permanent and gain 4 life. Swap for Bestial Incursion.'),
               C('Hapatra, the Desert Fang','hapatra-the-desert-fang.jpg','{2}{B}{B}{G}','Bring in against decks built around one big creature, in longer games when a high-cost card is in your graveyard. It needs two black. Swap for Theoretical Necromancer.'),
               C('Solve for Disappointment','solve-for-disappointment.jpg','{1}{B}','Bring in against slow decks, or ones built around a bomb, to take it out of their hand. Swap for Marwyn, the Preserver.'),
               C('Puppet Crafting','puppet-crafting.jpg','{1}{G}','Bring in against slow decks that let you set up a Heartwood token (from Hungering Puppetbeast or Konstrari Improviser) to turn into a 5/5. Swap for Budding Insurgent.'),
               C('Yargle, Glutton of Urborg','yargle-glutton-of-urborg.jpg','{4}{B}','Bring in against decks with little removal and few 3-power creatures, where a 9/3 for five dominates. Swap for Greenhouse Propagator.')],
 'Also considered': [C('Flourishing Grapple','flourishing-grapple-foil.jpg','{G}','Cheap fight spell, but its target must be red or white, so it is only good against those decks'),
                     C('Gardenize','gardenize.jpg','{1}{G}{G}','Ramps only when your creatures die, which is the wrong time'),
                     C('Loot, the Anomaly','loot-the-anomaly.jpg','{2}{B}','Printed -2/4; plays as a sturdy 2/4, but is the weakest three-drop')],
}
NOTE_BG4 = ('Compared with v3 there are two swaps: Vinelasher Adept comes in for Murmuring Volume and Inspired Tethermage for Teyo (to move a card from the crowded four slot to the thin three slot), and the lands go from 10 Forest and 7 Swamp to 9 and 8. '
            'Apex Witchstalker and Vinelasher Adept can both cycle for {2} to fetch any basic land, so the deck copes with a slow start and with flooding. '
            'The curve is 7 cards at two mana, 4 at three, 6 at four, 3 at five and 3 at six or more, with 17 creatures and 6 spells. '
            'Removal: Last Gasp, Silence the Echo, two Extended Absence, Compel Brutality and Yoshimaru. Fight and Compel Brutality work best with deathtouch (Cultivator and Rampart Hunter). '
            'Teyo and the second Rampart Hunter stay in the sideboard because another four-drop would crowd a curve that is already heavy there. '
            'Red-White got much deeper with the new cards, but it has less removal and smaller creatures, so this stays the best deck.')


# Black-Green v4 with the second Rampart Hunter in for Inspired Tethermage.
bg4h_creatures = copy.deepcopy(bg4_creatures)
bg4h_creatures['3 mana'] = [c for c in bg4h_creatures['3 mana'] if c['name'] != 'Inspired Tethermage']
bg4h_creatures['4 mana'].append(C('Rampart Hunter','rampart-hunter-copy-2.jpg','{3}{B}','Second copy: deathtouch 3/3 with a combat trick'))
bg4h_side = copy.deepcopy(bg4_side)
bg4h_side['Sideboard'] = [c for c in bg4h_side['Sideboard'] if c['name'] != 'Rampart Hunter']
for c in bg4h_side['Sideboard']:
    for k, v in c.items():
        if isinstance(v, str) and v.endswith('Swap for Inspired Tethermage.'):
            c[k] = v.replace('Swap for Inspired Tethermage.', 'Swap for Rampart Hunter.')
bg4h_side['Also considered'].insert(0, C('Inspired Tethermage','inspired-tethermage.jpg','{2}{G}','A plain 3/2 for three here, because its counters need a planeswalker; it was in v4 and came out for the second Rampart Hunter'))
NOTE_BG4H = ('Compared with v4 there is one swap: the second Rampart Hunter comes in for Inspired Tethermage, and the lands stay at 9 Forest and 8 Swamp. '
             'That gives three deathtouch bodies with Cultivator, so Compel Brutality and Yoshimaru kill almost anything. The cost is a heavier curve: 7 cards at two mana, 3 at three, 7 at four, 3 at five and 3 at six or more, still 17 creatures and 6 spells. '
             'Teyo and Cast Away Doubt now swap for Rampart Hunter instead of Tethermage. Apex Witchstalker and Vinelasher Adept can still cycle for {2} to fetch any basic land.')


# Black-Green v5: built from the whole 136-card collection, with the mana and curve checked by simulation.
bg5_creatures = {
 '2 mana': [C('Carnivorous Cultivator','carnivorous-cultivator.jpg','{1}{G}','Deathtouch 2/3 that gets lands back'),
            C('Marwyn, the Preserver','marwyn-the-preserver.jpg','{1}{G}','3/2 for two; makes your lands hexproof'),
            C('Sureshot Sower','sureshot-sower.jpg','{1}{G}','Reach, or discard to kill a flyer'),
            C('Yoshimaru, Scrappy Stray','yoshimaru-scrappy-stray.jpg','{1}{G}','1/1 for two; when it enters, another creature of yours fights one of theirs (removal on a body)')],
 '3 mana': [C('Budding Insurgent','budding-insurgent.jpg','{2}{G}','3/3 vigilance; can destroy an artifact or enchantment'),
            C('Greenhouse Propagator','greenhouse-propagator.jpg','{2}{G}','Mana creature that gains life'),
            C('Loot, the Anomaly','loot-the-anomaly.jpg','{2}{B}','Printed -2/4 but it deals combat damage as a positive 2, so it is a sturdy 2/4 early blocker')],
 '4 mana': [C('Rampart Hunter','rampart-hunter.jpg','{3}{B}','Deathtouch 3/3 with a combat trick'),
            C('Rampart Hunter','rampart-hunter-copy-2.jpg','{3}{B}','Second copy: deathtouch 3/3 with a combat trick'),
            C('Titanbones, Towering Heart','titanbones-towering-heart.jpg','{3}{G}','4/3 reach; grows whenever you gain life'),
            C('Jiang Yanggu, Never Alone','jiang-yanggu-never-alone.jpg','{3}{G}','2/2 that makes Mowu, a legendary 3/3 Dog token, and untaps your tokens each end step')],
 '5 mana': [C('Hungering Puppetbeast','hungering-puppetbeast.jpg','{3}{G}{G}','5/5 that makes a Heartwood token'),
            C('Wrecking Gecko','wrecking-gecko.jpg','{4}{G}','5/5 with ward 2; {6}{G}{G}: +4/+4 and trample'),
            C('Edgar, Moonlit Sovereign','edgar-moonlit-sovereign.jpg','{3}{G}{G}','Flash 4/4; gets two +1/+1 counters at your end step if you cast no spell that turn')],
 '6+ mana': [C('Apex Witchstalker','apex-witchstalker.jpg','{4}{B}{B}','6/4 menace; gains life; can fetch a basic land'),
             C('Vinelasher Adept','vinelasher-adept-foil.jpg','{4}{G}{G}','Reach; puts three +1/+1 counters on a creature (itself makes a 5/7). Or cycle it for {2} to fetch any basic land'),
             C('Ruric Thar, Magecrusher','ruric-thar-magecrusher.jpg','{5}{G}{G}','7/7 reach, vigilance, trample; hexproof until it deals combat damage')],
}
bg5_spells = {
 'Removal': [C('Last Gasp','last-gasp.jpg','{1}{B}','Instant: target creature gets -3/-3 until end of turn'),
             C('Compel Brutality','compel-brutality.jpg','{1}{G}','Your creature deals damage to theirs'),
             C('Extended Absence','extended-absence-foil.jpg','{3}{B}','Exile a creature or planeswalker (foil copy)'),
             C('Extended Absence','extended-absence-non-foil.jpg','{3}{B}','Exile a creature or planeswalker (non-foil copy)')],
 'Value': [C('Murmuring Volume','murmuring-volume.jpg','{3}','Taps for any colour, so it fixes black and gets you to five mana a turn early; {2}, tap, discard a card: draw a card'),
           C('Bestial Incursion','bestial-incursion.jpg','{3}{G}','4/4 trampler, with flashback for a second one')],
}
bg5_side = {
 'Sideboard': [C('Silence the Echo','silence-the-echo.jpg','{1}{B}','Bring in against decks built around one big creature or a planeswalker. It really costs five mana unless you sacrifice a creature. Swap for Loot, the Anomaly.'),
               C('Traxos, Scourge Eternal','traxos-scourge-eternal-foil.jpg','{4}','Colourless 5/4 trampler that only untaps when you cast a creature or artifact spell. Bring in against decks with no flyers to attack hard. Swap for Titanbones, Towering Heart.'),
               C('Yargle, Glutton of Urborg','yargle-glutton-of-urborg.jpg','{4}{B}','Bring in against decks with little removal and few 3-power creatures, where a 9/3 for five dominates. Swap for Greenhouse Propagator.'),
               C('Konstrari Improviser','konstrari-improviser.jpg','{1}{R/G}','Bring in against fast decks without flyers, for another two-drop that later makes a Heartwood. Swap for Sureshot Sower.'),
               C('Restore with Empathy','restore-with-empathy.jpg','{2}{G}','Bring in against removal-heavy decks in long games, to rebuy your best permanent and gain 4 life. Swap for Bestial Incursion.'),
               C('Solve for Disappointment','solve-for-disappointment.jpg','{1}{B}','Bring in against slow decks, or ones built around a bomb, to take it out of their hand. Swap for Marwyn, the Preserver.'),
               C('Hapatra, the Desert Fang','hapatra-the-desert-fang.jpg','{2}{B}{B}{G}','Bring in against one big creature in a long game, when a high-cost card is in your graveyard. It needs two black. Swap for Loot, the Anomaly.'),
               C('Puppet Crafting','puppet-crafting.jpg','{1}{G}','Bring in against slow decks once you have an artifact to turn into a 5/5 (a Heartwood from Hungering Puppetbeast, or Murmuring Volume). Swap for Marwyn, the Preserver.'),
               C('Cast Away Doubt','cast-away-doubt.jpg','{2}{B}','Bring in against slow decks when you are not racing, because it hurts you too (2 damage each). Swap for Murmuring Volume.')],
 'Also considered': [C('Theoretical Necromancer','theoretical-necromancer.jpg','{2}{B}','4/1 for three; dies to any blocker, so it was cut from v4'),
                     C('Inspired Tethermage','inspired-tethermage.jpg','{2}{G}','A plain 3/2 here, because its counters need a planeswalker; cut from v4'),
                     C('Teyo, Diamondblade Mage','teyo-diamondblade-mage.jpg','{3}{B}','Flash 3/1 that gives deathtouch, but the four slot is already full'),
                     C('Karn, Gilded Guardian','karn-gilded-guardian.jpg','{2/W}{2/U}{2/B}{2/R}{2/G}','Costs eight with only two colours, so too expensive')],
}
LANDS_BG5 = LANDS_BG
NOTE_BG5 = ('Changes from v4: Theoretical Necromancer, Inspired Tethermage and Silence the Echo come out; the second Rampart Hunter, Murmuring Volume and Loot, the Anomaly come in; lands go from 9 Forest and 8 Swamp to 10 and 7. '
            'Why: 15 of the 23 cards are green and only 7 are black (green has all four two-drops and four cards needing two green), so green needs the extra Forest: the chance of a Forest by turn two goes from 90% to 92%, and a Swamp by turn four dips from 92% to 89%, which is enough for black cards that mostly cost four or more. '
            'The two cut three-drops were the weakest cards (a 4/1 and a vanilla 3/2), and Silence the Echo costs five mana in practice. '
            'Murmuring Volume taps for any colour, which fixes black and gets you to five mana a turn early; in a simulation of the first seven turns it spent about 0.2 more mana a turn than v4 from turn four on. '
            'The second Rampart Hunter gives three deathtouch bodies with Cultivator, which makes Compel Brutality and Yoshimaru kill anything. '
            'Apex Witchstalker and Vinelasher Adept can both cycle for {2} to fetch any basic land, so the deck copes with both a slow start and flooding. '
            'The curve is 6 cards at two mana, 4 at three, 7 at four, 3 at five and 3 at six or more, with 17 creatures and 6 spells. '
            'Removal is Last Gasp, two Extended Absence, Compel Brutality and Yoshimaru, plus the Hunters\' deathtouch trick. If an opponent has a bomb you cannot exile, bring in Silence the Echo.')

# Black-Green v5 with one swap: Tinybones, Pocket Nuisance in for Wrecking Gecko.
bg5t_creatures = copy.deepcopy(bg5_creatures)
bg5t_creatures['3 mana'].append(C('Tinybones, Pocket Nuisance','tinybones-pocket-nuisance.jpg','{2}{B}','2/1; when it enters, each opponent discards a card, and whenever a player discards, it deals 1 damage to each opponent'))
bg5t_creatures['5 mana'] = [c for c in bg5t_creatures['5 mana'] if c['name'] != 'Wrecking Gecko']
bg5t_side = copy.deepcopy(bg5_side)
bg5t_side['Sideboard'].append(C('Wrecking Gecko','wrecking-gecko.jpg','{4}{G}','Bring in against decks with big creatures or flyers where you want a 5/5 with ward 2 that is hard to remove, or when the opponent has few cards to discard. Swap for Tinybones, Pocket Nuisance.'))
LANDS_BG5T = LANDS_BG
NOTE_BG5T = ('Change from v5: Wrecking Gecko comes out and Tinybones, Pocket Nuisance comes in; the lands stay at 10 Forest and 7 Swamp. '
             'Tinybones makes the opponent discard a card when it enters, and then deals 1 damage to them whenever anyone discards. '
             'That works with the deck\'s own discards: Murmuring Volume, Sureshot Sower, and cycling Apex Witchstalker or Vinelasher Adept each cost you a card but ping the opponent for 1. '
             'It also makes the curve lower: 5 cards at three mana and 2 at five, with 6 at two, 7 at four and 3 at six or more, still 17 creatures and 6 spells. '
             'The trade is that a 2/1 body is much smaller than a 5/5 with ward 2, so Wrecking Gecko goes back in against decks with big creatures. Tinybones is black, so this deck has 8 black cards against 14 green ones.')

# Black-Green v5 with Vraska, the Cutting Glare in for Loot, the Anomaly.
bg5v_creatures = copy.deepcopy(bg5_creatures)
bg5v_creatures['3 mana'] = [c for c in bg5v_creatures['3 mana'] if c['name'] != 'Loot, the Anomaly']
bg5v_creatures['3 mana'].append(C('Vraska, the Cutting Glare','vraska-the-cutting-glare-placeholder.jpg','{B}{B}{G}','4/4 deathtouch; if you control six or more lands when it enters, destroy target permanent an opponent controls (they get a Treasure). No photo yet, the page shows the official image'))
bg5v_side = copy.deepcopy(bg5_side)
for c in bg5v_side['Sideboard']:
    c['note'] = c['note'].replace('Swap for Loot, the Anomaly.', 'Swap for Vraska, the Cutting Glare.')
bg5v_side['Sideboard'].append(C('Loot, the Anomaly','loot-the-anomaly.jpg','{2}{B}','Bring in when you cannot find BB for Vraska, for a sturdy early blocker. Swap for Vraska, the Cutting Glare.'))
LANDS_BG5V = LANDS_BG
NOTE_BG5V = ('Change from v5: Loot, the Anomaly comes out and Vraska, the Cutting Glare comes in; the lands stay at 10 Forest and 7 Swamp. '
             'Vraska is a 4/4 deathtouch for three, and if you control six or more lands when she enters she destroys any permanent an opponent controls, which covers artifacts, enchantments and lands as well as the creatures and planeswalkers the rest of the removal handles. '
             'The catch is that she needs two black mana with only 7 Swamps (plus Murmuring Volume): about 57% by turn 4 and 69% by turn 6, so she is usually a turn 6 to 8 play, which is when her removal switches on anyway. '
             'The curve is 6 cards at two mana, 4 at three, 7 at four, 3 at five and 3 at six or more, still 17 creatures and 6 spells. '
             'Vraska has no photo in the collection yet, so her image on the page comes from Scryfall.')

# Black-Green v5 with Verdant Kraken in for Ruric Thar, Magecrusher.
bg5k_creatures = copy.deepcopy(bg5_creatures)
bg5k_creatures['6+ mana'] = [c for c in bg5k_creatures['6+ mana'] if c['name'] != 'Ruric Thar, Magecrusher']
bg5k_creatures['6+ mana'].append(C('Verdant Kraken','verdant-kraken-placeholder.jpg','{4}{G}{G}{G}','6/6; at the beginning of each player\'s upkeep you create a 3/3 Forest Tentacle land creature token that taps for {G}. No photo yet, the page shows the official image'))
bg5k_side = copy.deepcopy(bg5_side)
bg5k_side['Sideboard'].append(C('Ruric Thar, Magecrusher','ruric-thar-magecrusher.jpg','{5}{G}{G}','Bring in against decks with lots of targeted removal or few ways to chump a 7/7 trampler. Swap for Verdant Kraken.'))
LANDS_BG5K = LANDS_BG
NOTE_BG5K = ('Change from v5: Ruric Thar, Magecrusher comes out and Verdant Kraken comes in; the lands stay at 10 Forest and 7 Swamp. '
             'The Kraken costs seven like Ruric Thar, so the curve does not change, but it needs GGG as well. It makes a 3/3 land creature at every player\'s upkeep, so you get two a turn cycle, and those tokens tap for green. '
             'It is slow: only about 35% of games have seven lands by turn 8, and the deck already has Apex Witchstalker and Vinelasher Adept at six. Vinelasher Adept and Apex Witchstalker can still cycle for a basic land to help get there. '
             'The curve is 6 cards at two mana, 4 at three, 7 at four, 3 at five and 3 at six or more, with 17 creatures and 6 spells. '
             'Verdant Kraken has no photo in the collection yet, so its image on the page comes from Scryfall.')

# Black-Green v4 (two Rampart Hunters) with Vraska, the Cutting Glare in for Theoretical Necromancer.
bg4v_creatures = copy.deepcopy(bg4h_creatures)
bg4v_creatures['3 mana'] = [c for c in bg4v_creatures['3 mana'] if c['name'] != 'Theoretical Necromancer']
bg4v_creatures['3 mana'].append(C('Vraska, the Cutting Glare','vraska-the-cutting-glare-placeholder.jpg','{B}{B}{G}','4/4 deathtouch; if you control six or more lands when it enters, destroy target permanent an opponent controls (they get a Treasure). No photo yet, the page shows the official image'))
bg4v_side = copy.deepcopy(bg4h_side)
for c in bg4v_side['Sideboard']:
    c['note'] = c['note'].replace('Swap for Theoretical Necromancer.', 'Swap for Vraska, the Cutting Glare.')
bg4v_side['Also considered'].insert(0, C('Theoretical Necromancer','theoretical-necromancer.jpg','{2}{B}','4/1 for three that dies to any blocker; it was in v4 and came out for Vraska'))
NOTE_BG4V = ('Compared with Black-Green v4 (two Rampart Hunters) there is one swap: Theoretical Necromancer comes out and Vraska, the Cutting Glare comes in; the lands stay at 9 Forest and 8 Swamp. '
             'Vraska is a 4/4 deathtouch for three, and if you control six or more lands when she enters she destroys any permanent an opponent controls, which covers artifacts, enchantments and lands as well as the creatures and planeswalkers the rest of the removal handles. '
             'She needs two black mana, and 8 Swamps gives about 66% by turn 4 and 77% by turn 6, so she is usually a turn 6 to 8 play, which is when her removal switches on anyway. '
             'The curve is unchanged: 7 cards at two mana, 3 at three, 7 at four, 3 at five and 3 at six or more, with 17 creatures and 6 spells. '
             'Vraska has no photo in the collection yet, so her image on the page comes from Scryfall.')

# Black-Green v4 (two Rampart Hunters) with Verdant Kraken in for Ruric Thar, Magecrusher.
bg4k_creatures = copy.deepcopy(bg4h_creatures)
bg4k_creatures['6+ mana'] = [c for c in bg4k_creatures['6+ mana'] if c['name'] != 'Ruric Thar, Magecrusher']
bg4k_creatures['6+ mana'].append(C('Verdant Kraken','verdant-kraken-placeholder.jpg','{4}{G}{G}{G}','6/6; at the beginning of each player\'s upkeep you create a 3/3 Forest Tentacle land creature token that taps for {G}. No photo yet, the page shows the official image'))
bg4k_side = copy.deepcopy(bg4h_side)
bg4k_side['Sideboard'].append(C('Ruric Thar, Magecrusher','ruric-thar-magecrusher.jpg','{5}{G}{G}','Bring in against decks with few ways to chump a 7/7 trampler or little targeted removal. Swap for Verdant Kraken.'))
NOTE_BG4K = ('Compared with Black-Green v4 (two Rampart Hunters) there is one swap: Ruric Thar, Magecrusher comes out and Verdant Kraken comes in; the lands stay at 9 Forest and 8 Swamp. '
             'The Kraken costs seven like Ruric Thar, so the curve does not change, but it needs GGG as well. It makes a 3/3 land creature at every player\'s upkeep, so you get two a turn cycle, and those tokens tap for green. '
             'It is slow: only about 35% of games have seven lands by turn 8, with only 9 Forests for the GGG. Apex Witchstalker and Vinelasher Adept can still cycle for {2} to fetch a basic land. '
             'The curve is 7 cards at two mana, 3 at three, 7 at four, 3 at five and 3 at six or more, with 17 creatures and 6 spells. '
             'Verdant Kraken has no photo in the collection yet, so its image on the page comes from Scryfall.')

DECKS = [
 dict(id='black-green-4-hunters-vraska', title='Black-Green v4 (two Hunters, Vraska)', data=(bg4v_creatures, bg4_spells, bg4v_side), file='black-green-4-two-rampart-hunters-vraska-the-cutting-glare.dck', lands=LANDS_BG4, note=NOTE_BG4V,
      intro='Black-Green v4 (two Rampart Hunters) with one swap: Vraska, the Cutting Glare comes in for Theoretical Necromancer. She is a deathtouch 4/4 for three that, late in the game, also destroys any permanent. Tap any card to see it full size.'),
 dict(id='black-green-4-hunters-kraken', title='Black-Green v4 (two Hunters, Verdant Kraken)', data=(bg4k_creatures, bg4_spells, bg4k_side), file='black-green-4-two-rampart-hunters-verdant-kraken.dck', lands=LANDS_BG4, note=NOTE_BG4K,
      intro='Black-Green v4 (two Rampart Hunters) with one swap: Verdant Kraken comes in for Ruric Thar, Magecrusher. It is a 6/6 for seven that makes a 3/3 land creature at every upkeep. Tap any card to see it full size.'),
 dict(id='black-green-5-vraska', title='Black-Green v5 (Vraska)', data=(bg5v_creatures, bg5_spells, bg5v_side), file='black-green-5-vraska-the-cutting-glare.dck', lands=LANDS_BG5V, note=NOTE_BG5V,
      intro='Black-Green v5 with one swap: Vraska, the Cutting Glare comes in for Loot, the Anomaly. She is a deathtouch 4/4 for three that, late in the game, also destroys any permanent. Tap any card to see it full size.'),
 dict(id='black-green-5-kraken', title='Black-Green v5 (Verdant Kraken)', data=(bg5k_creatures, bg5_spells, bg5k_side), file='black-green-5-verdant-kraken.dck', lands=LANDS_BG5K, note=NOTE_BG5K,
      intro='Black-Green v5 with one swap: Verdant Kraken comes in for Ruric Thar, Magecrusher. It is a 6/6 for seven that makes a 3/3 land creature at every upkeep. Tap any card to see it full size.'),
 dict(id='black-green-4-two-hunters', title='Black-Green v4 (two Rampart Hunters)', data=(bg4h_creatures, bg4_spells, bg4h_side), file='black-green-4-two-rampart-hunters.dck', lands=LANDS_BG4, note=NOTE_BG4H,
      intro='Black-Green v4 with one swap: the second Rampart Hunter comes in for Inspired Tethermage. It adds another deathtouch blocker for Compel Brutality and Yoshimaru to work with. Tap any card to see it full size.'),
 dict(id='black-green-5-tinybones', title='Black-Green v5 (Tinybones)', data=(bg5t_creatures, bg5_spells, bg5t_side), file='black-green-5-wrecking-gecko-tinybones-pocket-nuisance.dck', lands=LANDS_BG5T, note=NOTE_BG5T,
      intro='Black-Green v5 with one swap: Tinybones, Pocket Nuisance comes in for Wrecking Gecko. It makes the opponent discard and pings them whenever anyone discards, which suits the cards in this deck that discard or cycle. Tap any card to see it full size.'),
 dict(id='black-green-5', title='Black-Green v5', data=(bg5_creatures, bg5_spells, bg5_side), file='black-green-5.dck', lands=LANDS_BG5, note=NOTE_BG5,
      intro='The best deck from my whole collection, now 136 cards. It is Black-Green v4 with three swaps (the second Rampart Hunter, Murmuring Volume and Loot, the Anomaly in; Theoretical Necromancer, Inspired Tethermage and Silence the Echo out) and 10 Forest and 7 Swamp to match how green the deck is. Tap any card to see it full size.'),
 dict(id='black-green-4', title='Black-Green v4', data=(bg4_creatures, bg4_spells, bg4_side), file='black-green-4.dck', lands=LANDS_BG4, note=NOTE_BG4,
      intro='The best deck before v5. It is Black-Green v3 with two swaps, Vinelasher Adept for Murmuring Volume and Inspired Tethermage for Teyo, and 9 Forest and 8 Swamp. It has the most removal, the biggest creatures and two ways to fetch a basic land. Tap any card to see it full size.'),
 dict(id='black-green', title='Black-Green', data=(creatures, spells, side), file='black-green.dck', lands=LANDS_BG, note=NOTE_BG,
      intro='A 40-card deck built from my Reality Fracture cards. Green carries the early game and the big finishers. Black adds removal and graveyard value. Tap any card to see it full size.'),
 dict(id='eddy', title='Eddy', data=make_eddy(), file='eddy.dck', lands=LANDS_BG, note=NOTE_BG,
      intro='The same deck with one swap: Yargle, Glutton of Urborg comes in for Greenhouse Propagator. That trades a mana creature for a big 9/3 body. Tap any card to see it full size.'),
 dict(id='black-green-2', title='Black-Green v2', data=(bg2_creatures, bg2_spells, bg2_side), file='black-green-2.dck', lands=LANDS_BG, note=NOTE_BG2,
      intro='The Black-Green deck with four swaps. Four cards come out (Hapatra, Restore with Empathy, Emergency Phytomedic and Tinybones) and four come in: Murmuring Volume, Cast Away Doubt, Afterthought Sentry and Loot, the Anomaly. That fixes the black mana, adds card draw and gives you a blocker that can fly. Tap any card to see it full size.'),
 dict(id='black-green-3', title='Black-Green v3', data=(bg3_creatures, bg3_spells, bg3_side), file='black-green-3.dck', lands=LANDS_BG, note=NOTE_BG3,
      intro='The best deck from my collection before the latest batch of cards. It is Black-Green v2 with four swaps: Last Gasp, Yoshimaru, Jiang Yanggu and Edgar come in; Konstrari Improviser, Afterthought Sentry, Loot, the Anomaly and Cast Away Doubt go out. Tap any card to see it full size.'),
 dict(id='white-blue', title='White-Blue Flyers', data=(wu_creatures, wu_spells, wu_side), file='white-blue-flyers.dck', lands=LANDS_WU, note=NOTE_WU,
      intro='A different deck from the same cards: ten flyers and a surveil theme. Saheeli turns every surveil into a Thopter, and Way of the Mind Sculptor and Campus Crier make Jace planeswalkers that surveil and draw. It has less removal than the black-green decks, so it wins by evasion and card quality. Tap any card to see it full size.'),
 dict(id='white-red', title='White-Red', data=(wr_creatures, wr_spells, wr_side), file='white-red.dck', lands=LANDS_WR, note=NOTE_WR,
      intro='The best deck I can build from everything except the black-green cards. White supplies the best creatures: a run of cheap flyers, Blossom-Blessed Angel and Saheeli. Red adds the burn (No Admittance and Wrath of the Bloodmane, with Memory Trap and Gideon\'s Memorial from white) and two Heartstring Pullers. Tap any card to see it full size.'),
]
