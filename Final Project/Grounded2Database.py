# Hayden Fillmore

    # This program is meant to make a creature database for Grounded 2.
    # It should be relatively simple as it's just a nested dictionary, but I've already chosen Poker for my final and this idea was on the back burner.
    # Might update it whenever there's a new update, however everything up to the Rot and Ruin update will do.
    # Some values may be inaccurate, but I do plan on going through and revalidating them.
    # Also I finished the comments :D

# ==========

# This function prompts for a selection and accepts RETURN or a valid number from the options list.
def SelectOption(Options, Prompt):
    Selection = input(Prompt).strip()

    if Selection.upper() == "RETURN":
        return None
    
    if Selection.isdigit():
        Number = int(Selection)
        if 1 <= Number <= len(Options):
            return Options[Number - 1]

    # This section checks for a case-insensitive text match when the input is not a valid number.
    Match = next((Option for Option in Options if str(Option).lower() == Selection.lower()), None)

    if Match is None:
        print("\nInvalid selection.")

    return Match

# ==========

CreatureDatabase = {
    'Aphid': {
        'Stats': {'Description': 'A tiny harmless sausage shaped bug found in grassy areas around the park. Becomes raw aphid meat on death.', 'Tier': 1, 'Health': 12, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 'N/A', 'StunCooldown': 'N/A'},
        'Combat': {'Aggression': 'Harmless', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Raw Aphid Meat (1)', 'Aphid Honeydew (Passive Drop)'], 'Rare': ['Raw Aphid Meat (0-6)', 'Aphid Honeydew (0-4)', 'Speed Droplet']},
        'Spawns': {'Environments': ['Bridge', 'Ceremony Area', 'Croquet Court', 'Entrance Area', 'Gnarly Bark', 'Greenhouse', 'Greenhouse Surroundings', 'Fire Pit', 'Ice Cream Cart Surroundings', 'Pergola Area', 'Picnic Table Area', 'Pine Hill', 'Pumpkin Patch', 'Skunk Pond', 'Snackbar Front Area', 'Statue Area', 'Veggie Garden'], 'MixRs': []},
    },
    'Weevil': {
        'Stats': {'Description': 'A tiny creature that lumbers around the grassy areas. Can drop raw weevil meat and weevil nose on death.', 'Tier': 1, 'Health': 50, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 'N/A', 'StunCooldown': 'N/A'},
        'Combat': {'Aggression': 'Harmless', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Raw Weevil Meat (1)', 'Weevil Nose (0-1)'], 'Rare': ['Mushroom Chunk (0-1)', 'Raw Weevil Meat (0-1)']},
        'Spawns': {'Environments': ['Bridge', 'Ceremony Area', 'Croquet Court', 'Entrance Area', 'Fire Pit', 'Gnarly Bark', 'Greenhouse Surroundings', 'Ice Cream Cart Surroundings', 'Pergola Area', 'Picnic Table Area', 'Pine Hill', 'Pumpkin Patch', 'Skunk Pond', 'Snackbar Front Area', 'Statue Area'], 'MixRs': []},
    },
    'Grub': {
        'Stats': {'Description': 'A harmless subterranean insect that needs to be unearthed with a shovel. Drops grub sludge, grub hide, and raw grub meat on death.', 'Tier': 1, 'Health': 48, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 'N/A', 'StunCooldown': 'N/A'},
        'Combat': {'Aggression': 'Harmless', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Grub Sludge (1-6)', 'Grub Hide (1-3)', 'Raw Grub Meat (0-1)'], 'Rare': ['Grub Sludge (0-2)', 'Grub Hide (0-3)']},
        'Spawns': {'Environments': ['Ceremony Area', 'Croquet Court', 'Entrance Area', 'Fire Pit', 'Greenhouse Surroundings', 'Ice Cream Cart Surroundings', 'Minor Caves', 'Picnic Table Area', 'Pumpkin Patch', 'Snackbar Front Area', 'Statue Area', 'Stolen Optical Disk Cave', 'Veggie Garden'], 'MixRs': []},
    },
    'Gnat': {
        'Stats': {'Description': 'An annoying but harmless flying pest found mainly around pools of water. Drops gnat fuzz and raw gnat meat on death.', 'Tier': 1, 'Health': 20, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 'N/A', 'StunCooldown': 'N/A'},
        'Combat': {'Aggression': 'Harmless', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Gnat Fuzz (1-3)', 'Raw Gnat Meat (1)'], 'Rare': ['Apple Bits (0-1)', 'Billy Hog Bite (0-1)', 'Cookie Sandwich Bits (0-1)', 'Gnat Fuzz (0-1)', 'Raw Gnat Meat (0-1)']},
        'Spawns': {'Environments': ['Ceremony Area', 'Croquet Court', 'Entrance Area', 'Fire Pit', 'Greenhouse Surroundings', 'Ice Cream Cart Surroundings', 'Picnic Table Area', 'Pine Hill', 'Pumpkin Patch', 'Snackbar Front Area', 'Statue Area'], 'MixRs': []},
    },
    'Tadpole': {
        'Stats': {'Description': 'A docile creature that swins in the shallows of the pond. Drops raw tadpole meat on death', 'Tier': 1, 'Health': None, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Harmless', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': None, 'Rare': None},
        'Spawns': {'Environments': ['Bridge', 'Gnarly Bark', 'Skunk Pond'], 'MixRs': None},
    },
    'Water Boatman': {
        'Stats': {'Description': 'A gentle bug that swims gracefully in the pond. Drops water boatman fin on death.', 'Tier': 1, 'Health': None, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Harmless', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': None, 'Rare': None},
        'Spawns': {'Environments': ['Bridge', 'Gnarly Bark', 'Skunk Pond'], 'MixRs': None},
    },
    'Caterpillar': {
        'Stats': {'Description': 'A butterfly larva readying a spectacular transformation! Can drop caterpillar hide, goop, and meat on death.', 'Tier': 2, 'Health': 300, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 'N/A', 'StunCooldown': 'N/A'},
        'Combat': {'Aggression': 'Harmless', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Caterpillar Goop (1-5)', 'Raw Caterpillar Meat (1-2)', 'Spine Nub (1-4)'], 'Rare': ['Caterpillar Goop (0-3)', 'Spine Nub (0-1)']},
        'Spawns': {'Environments': ['Axl Fight', 'Bridge', 'Croquet Court', 'Entrance Area', 'Gnarly Bark', 'Ice Cream Cart Surroundings', 'Picnic Table Area', 'Pine Hill', 'Pumpkin Patch', 'Skunk Pond', 'Snackbar Front Area', 'Veggie Garden'], 'MixRs': None},
    },
    'Baby Garden Snail': {
        'Stats': {'Description': 'Drops raw snail meat and slime. Bust the shell to collect garden snail fragments.', 'Tier': 3, 'Health': 400, 'Weaknesses': {'Salty': 50, 'Fresh': 25}, 'Resistances': None, 'BuildupWeaknesses': {'Chill': 300}, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': ['Eyes'], 'StunThreshold': 15, 'StunCooldown': '5 Sec'},
        'Combat': {'Aggression': 'Harmless', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Garden Snail Slime (1-3)', 'Raw Snail Meat (2)', 'Garden Snail Fragment (4)'], 'Rare': ['Garden Snail Slime (0-5)']},
        'Spawns': {'Environments': ['Bridge', 'Ceremony Area', 'Croquet Court', 'Entrance Area', 'Fire Pit', 'Gnarly Bark', 'Greenhouse Surroundings', 'Ice Cream Cart Surroundings', 'Pergola Area', 'Picnic Table Area', 'Pine Hill', 'Pumpkin Patch', 'Skunk Pond', 'Snackbar Front Area', 'Statue Area', 'Veggie Garden'], 'MixRs': None},
    },
    'Garden Snail': {
        'Stats': {'Description': 'A common gastropod found around the park. Drops raw meat and eye stalks on death. Bust the shell to collect garden snail fragments.', 'Tier': 3, 'Health': 800, 'Weaknesses': {'Salty': 50, 'Fresh': 25}, 'Resistances': None, 'BuildupWeaknesses': {'Chill': 200}, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': ['Eyes'], 'StunThreshold': 50, 'StunCooldown': '5 Sec'},
        'Combat': {'Aggression': 'Harmless', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Garden Snail Eyestalk (0-2)', 'Garden Snail Slime (1-3)', 'Raw Snail Meat (2)', 'Garden Snail Fragment (4)'], 'Rare': ['Garden Snail Slime (0-5)']},
        'Spawns': {'Environments': ['Bridge', 'Ceremony Area', 'Croquet Court', 'Entrance Area', 'Fire Pit', 'Gnarly Bark', 'Greenhouse Surroundings', 'Ice Cream Cart Surroundings', 'Pergola Area', 'Picnic Table Area', 'Pine Hill', 'Pumpkin Patch', 'Skunk Pond', 'Snackbar Front Area', 'Statue Area', 'Veggie Garden'], 'MixRs': None},
    },
    'Woolly Aphid': {
        'Stats': {'Description': 'These fluffy fairies roam the garden in search of sap and veggies. Drops woolly aphid fuzz and raw wooly aphid meat on death.', 'Tier': 3, 'Health': 12, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 'N/A', 'StunCooldown': 'N/A'},
        'Combat': {'Aggression': 'Harmless', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Raw Woolly Aphid Meat (1)', 'Woolly Aphid Fuzz (1-3)'], 'Rare': ['Aphid Honeydew (0-4)', 'Raw Woolly Aphid Meat (0-2)', 'Woolly Aphid Fuzz (0-3)', 'Frozen Droplet']},
        'Spawns': {'Environments': ['Croquet Court', 'Gnarly Bark', 'Greenhouse', 'Greenhouse Surroundings', 'Ice Cream Cart Surroundings', 'Pergola Area', 'Pumpkin Patch', 'Skunk Pond', 'Veggie Garden'], 'MixRs': []},
    },
    'Termite Larva': {
        'Stats': {'Description': "A little baby termite. Hasn't decided yet between becoming a worker or a soldier.", 'Tier': 4, 'Health': 100, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Harmless', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Termite Larva Hide (1-2)'], 'Rare': ['Termite Larva Hide (0-2)']},
        'Spawns': {'Environments': ['Wood Pile'], 'MixRs': None},
    },
    'Termite Queen': {
        'Stats': {'Description': 'The queen of the nest leaves the fighting to her subjects while she produces an endless supply of heirs.', 'Tier': 4, 'Health': None, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Harmless', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': None, 'Rare': None},
        'Spawns': {'Environments': ['Wood Pile'], 'MixRs': None},
    },
    'Crow': {
        'Stats': {'Description': None, 'Tier': 5, 'Health': None, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Harmless', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Crow Feather (Passive Drop), Crow Feather (1-6)'], 'Rare': None},
        'Spawns': {'Environments': ['Ceremony Area', 'Ice Cream Cart Surroundings', 'Picnic Table Area', 'Pumpkin Patch', 'Skunk Pond', 'Statue Area'], 'MixRs': None},
    }, 
    'Red Worker Ant': {
        'Stats': {'Description': 'Harmless unless attacked, this creature patrols the around Pine Hills. Can drop red ant head and red ant part on death.', 'Tier': 1, 'Health': 120, 'Weaknesses': {'Spicy': 25, 'Stabbing': 25}, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': ['Eyes'], 'StunThreshold': 15, 'StunCooldown': '5 Sec'},
        'Combat': {'Aggression': 'Neutral', 'Attacks': {'Bite': {'Damage': 18, 'DamageType': 'Chopping'}, 'ChargedBite': {'Damage': 25, 'DamageType': 'Chopping'}}, 'InflictedDamageTypes': ['Chopping'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Red Ant Head (0-1)', 'Red Ant Part (1-2)'], 'Rare': ['Red Ant Head (0-1)', 'Red Ant Part (0-3)']},
        'Spawns': {'Environments': ['Ceremony Area', 'Croquet Court', 'Entrance Area', 'Fire Pit', 'Picnic Table Area', 'Red Anthills', 'Snackbar Front Area', 'War-Torn Anthill'], 'MixRs': None},
    },
    'Ladybug': {
        'Stats': {'Description': 'Trundles through the park looking for aphid snacks. Can drop ladybug head and ladybug part on death.', 'Tier': 2, 'Health': 1600, 'Weaknesses': {'Fresh': 30, 'Smashing': 15}, 'Resistances': {'Spicy': 25, 'Stabbing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Sizzle': 25}, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': ['Legs'], 'StunThreshold': 75, 'StunCooldown': '5 Sec'},
        'Combat': {'Aggression': 'Neutral', 'Attacks': {'Bite': {'Damage': 75, 'DamageType': 'Chopping'}, 'Running Charge': {'Damage': 120, 'DamageType': 'Chopping'}, 'Side Hit': {'Damage': 100, 'DamageType': 'Smashing'}, 'Back Buck': {'Damage': 120, 'DamageType': 'Smashing'}}, 'InflictedDamageTypes': ['Chopping', 'Smashing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Ladybug Head (0-1)', 'Ladybug Part (1-5)'], 'Rare': ['Ladybug Head (0-1)', 'Ladybug Part (0-3)']},
        'Spawns': {'Environments': ['Bridge', 'Ceremony Area', 'Croquet Court', 'Entrance Area', 'Gnarly Bark', 'Greenhouse Surroundings', 'Ice Cream Cart Surroundings', 'Pergola Area', 'Picnic Table Area', 'Pine Hill', 'Pumpkin Patch', 'Skunk Pond', 'Snackbar Front Area', 'Statue Area', 'Veggie Garden'], 'MixRs': None},
    },
    'Bee': {
        'Stats': {'Description': 'A noble creature that surveys most of the park looking for nectar from flowering plants. Can drop bee fuzz, bee stinger, and pollen on death.', 'Tier': 2, 'Health': 500, 'Weaknesses': {'Sour': 15, 'Slashing': 15}, 'Resistances': {'Smashing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': ['Eyes'], 'StunThreshold': 50, 'StunCooldown': '20 Sec'},
        'Combat': {'Aggression': 'Neutral', 'Attacks': {'Bite': {'Damage': 50, 'DamageType': 'Stabbing'}, 'Combo Sting': {'Damage': 60, 'DamageType': 'Stabbing'}, 'Charged Sting': {'Damage': 80, 'DamageType': 'Stabbing'}, 'Pollen Cloud': {'Damage': 25, 'DamageType': 'Generic'}}, 'InflictedDamageTypes': ['Stabbing', 'Generic'], 'InflictedStatusEffects': ['Movement Speed Reduction (Pollen Cloud)']},
        'Drops': {'Standard': ['Bee Fuzz (1-3)', 'Bee Stinger (0-1)', 'Pollen (When On Legs)'], 'Rare': ['Bee Fuzz (0-3)', 'Bee Stinger (0-1)', 'Pollen (0-1)']},
        'Spawns': {'Environments': ['Sparsely In Most Areas'], 'MixRs': None},
    },
    'Blue Butterfly': {
        'Stats': {'Description': 'Floats around flower beds and milkweeds. Can drop butterfly fuzz and scales on death.', 'Tier': 2, 'Health': 500, 'Weaknesses': {'Spicy': 15, 'Slashing': 15}, 'Resistances': {'Fresh': 50, 'Smashing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Chill': 75}, 'BuildupDamageResistance': None, 'BuildupImmunities': ['Dust'], 'Weakpoints': None, 'StunThreshold': 30, 'StunCooldown': '12 Sec'},
        'Combat': {'Aggression': 'Neutral', 'Attacks': {'Divebomb Headbutt': {'Damage': 25, 'DamageType': 'Smashing'}, '3-Combo Bite': {'Damage': 20, 'DamageType': 'Smashing'}, 'Chilling Gust': {'Damage': 35, 'DamageType': 'Smashing'}}, 'InflictedDamageTypes': ['Smashing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Blue Butterfly Chunk (1-5)', 'Blue Butterfly Scales (0-2)', 'Blue Butterfly Wing (0-1)'], 'Rare': ['Blue Butterfly Chunk.png Blue Butterfly Chunk (0-4)', 'Blue Butterfly Scales (0-1)', 'Shivering Scale (0-1)']},
        'Spawns': {'Environments': ['Bridge', 'Croquet Court', 'Entrance Area', 'Fire Pit', 'Gnarly Bark', 'Gnarly Grotto', 'Greenhouse Surroundings', 'Ice Cream Cart Surroundings', 'Skunk Pond', 'Snackbar Front Area', 'Veggie Garden'], 'MixRs': None},
    },
    'Cockroach Nymph': {
        'Stats': {'Description': 'Voracious little blighters that devour everything. Can drop roach chunks on death.', 'Tier': 2, 'Health': 400, 'Weaknesses': None, 'Resistances': {'Fresh': 25, 'Spicy': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Chill': 50, 'Sizzle': 50, 'Venom': 50}, 'BuildupDamageResistance': {'Venom': 25}, 'BuildupImmunities': ['Woozy'], 'Weakpoints': None, 'StunThreshold': 70, 'StunCooldown': '5 sec'},
        'Combat': {'Aggression': 'Neutral', 'Attacks': {'Bite': {'Damage': 15, 'DamageType': 'Stabbing'}}, 'InflictedDamageTypes': ['Stabbing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Roach Chunk (1-3)'], 'Rare': ['Roach Chunk (0-3)']},
        'Spawns': {'Environments': ['Bridge', 'Axl Fight', 'Croquet Court', 'Entrance Area', 'Fire Pit', 'Gnarly Grotto', 'Greenhouse', 'Greenhouse Surroundings', 'Ice Cream Cart Surroundings', 'Minor Caves', 'Pergola Area', 'Picnic Table Area', 'Pumpkin Patch', 'Snackbar Front Area', 'Toxic Anthill'], 'MixRs': None},
    },
    'Cockroach': {
        'Stats': {'Description': 'Tenacious and resourceful insects that scavenge through trash. Can drop roach chunks and roach head on death.', 'Tier': 2, 'Health': 1000, 'Weaknesses': None, 'Resistances': {'Fresh': 25, 'Spicy': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Chill': 50, 'Sizzle': 50, 'Venom': 50}, 'BuildupDamageResistance': {'Venom': 25}, 'BuildupImmunities': ['Woozy'], 'Weakpoints': None, 'StunThreshold': 70, 'StunCooldown': '5 Sec'},
        'Combat': {'Aggression': 'Neutral', 'Attacks': {'Bite': {'Damage': 30, 'DamageType': 'Stabbing'}, '3-Hit Combo Bite': {'Damage': 25, 'DamageType': 'Stabbing'}, 'Side Kick': {'Damage': 25, 'DamageType': 'Stabbing'}, 'Headless Ram': {'Damage': 25, 'DamageType': 'Stabbing'}}, 'InflictedDamageTypes': ['Stabbing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Roach Chunk (2-4)', 'Roach Head (0-1)'], 'Rare': ['Apple Bits (0-1)', 'Billy Hog Bite (0-1)', 'Cookie Sandwich Bits (0-1)', 'Roach Chunk (0-4)', 'Rotten Food (0-1)', 'Spoiled Meat (0-1)']},
        'Spawns': {'Environments': ['Bridge', 'Axl Fight', 'Minor Caves', 'Entrance Area', 'Fire Pit', 'Gnarly Grotto', 'Greenhouse', 'Greenhouse Surroundings', 'Ice Cream Cart Surroundings', 'Pergola Area', 'Pumpkin Patch', 'Snackbar Front Area', 'Toxic Anthill', 'Veggie Garden'], 'MixRs': None},
    },
    'Black Worker Ant': {
        'Stats': {'Description': 'A heartier ant that patrols the vegetable garden and lives in the black anthill. Can drop black ant head and black ant part on death.', 'Tier': 3, 'Health': 425, 'Weaknesses': {'Spicy': 25, 'Water': 100, 'Stabbing': 25}, 'Resistances': {'Sour': 75}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': ['Tang'], 'Weakpoints': ['Eyes'], 'StunThreshold': 25, 'StunCooldown': '15 Sec'},
        'Combat': {'Aggression': 'Neutral', 'Attacks': {'Bite': {'Damage': 48, 'DamageType': 'Chopping'}, 'ChargedBite': {'Damage': 55, 'DamageType': 'Chopping'}}, 'InflictedDamageTypes': ['Chopping'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Black Ant Head (0-1)', 'Black Ant Part (1-2)'], 'Rare': ['Black Ant Egg (0-2)', 'Black Ant Part (0-5)']},
        'Spawns': {'Environments': ['Black Anthills', 'Gnarly Bark', 'Greenhouse Surroundings', 'Pergola Area', 'Pumpkin Patch', 'Veggie Garden'], 'MixRs': None},
    },
    'Cricket': {
        'Stats': {'Description': 'These chirping insects put on a show at night but are lazy during the day. Can drop their powerful drumstick legs, head, and cricket parts on death.', 'Tier': 3, 'Health': 1400, 'Weaknesses': {'Fresh': 15}, 'Resistances': {'Spicy': 25, 'Stabbing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 75, 'StunCooldown': '5 Sec'},
        'Combat': {'Aggression': 'Neutral', 'Attacks': {'3-Hit Combo Bite': {'Damage': 88, 'DamageType': 'Stabbing'}, 'Charged Headbutt': {'Damage': 112, 'DamageType': 'Stabbing'}, 'Back Kick': {'Damage': 95, 'DamageType': 'Stabbing'}, 'Leap of Faith': {'Damage': 120, 'DamageType': 'Stabbing'}}, 'InflictedDamageTypes': ['Stabbing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Cricket Drumstick (0-2)', 'Cricket Head (0-1)', 'Cricket Part (1-5)'], 'Rare': ['Fabulous Femur (0-1)', 'Cricket Part (0-4)']},
        'Spawns': {'Environments': ['Gnarly Bark', 'Greenhouse', 'Greenhouse Surroundings', 'Ice Cream Cart Surroundings', 'Pergola Area', 'Pumpkin Patch', 'Veggie Garden'], 'MixRs': None},
    },
    'Firefly': {
        'Stats': {'Description': 'Hovers and grazes near the garden at night and sleeps during the day. Can drop glow goo and firefly shell on death.', 'Tier': 3, 'Health': 495, 'Weaknesses': {'Stabbing': 50}, 'Resistances': {'Spicy': 50, 'Smashing': 50, 'Damage': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 30, 'StunCooldown': '20 Sec'},
        'Combat': {'Aggression': 'Neutral', 'Attacks': {'GooShot': {'Damage': 60, 'DamageType': 'Smashing'}}, 'InflictedDamageTypes': ['Smashing'], 'InflictedStatusEffects': ['Movement Speed Reduction']},
        'Drops': {'Standard': ['Firefly Shell (0-2)', 'Glow Goo (1-3)'], 'Rare': ['Firefly Shell (0-3)', 'Glow Goo (0-8)']},
        'Spawns': {'Environments': ['Bridge', 'Gnarly Bark', 'Greenhouse', 'Pergola Area', 'Pumpkin Patch', 'Skunk Pond', 'Veggie Garden'], 'MixRs': None},
    },
    'Potato Beetle': {
        'Stats': {'Description': 'The scourge of the garden, feasting during the autumn harvest. Can drop potato beetle shell and its head on death.', 'Tier': 3, 'Health': 2000, 'Weaknesses': {'Fresh': 15, 'Smashing': 15}, 'Resistances': {'Spicy': 25, 'Stabbing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': ['Legs'], 'StunThreshold': 75, 'StunCooldown': '5 sec'},
        'Combat': {'Aggression': 'Neutral', 'Attacks': {'Bite': {'Damage': 85, 'DamageType': 'Chopping'}, 'Running Charge': {'Damage': 130, 'DamageType': 'Chopping'}, 'Side Hit': {'Damage': 110, 'DamageType': 'Smashing'}, 'Back Buck': {'Damage': 130, 'DamageType': 'Smashing'}}, 'InflictedDamageTypes': ['Chopping', 'Smashing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Potato Beetle Head (0-1)', 'Potato Beetle Shell (1-5)'], 'Rare': ['Potato Beetle Head (0-1)', 'Potato Beetle Shell (0-3)']},
        'Spawns': {'Environments': ['Bridge', 'Greenhouse Surroundings', 'Pergola Area', 'Pumpkin Patch', 'Veggie Garden'], 'MixRs': None},
    },
    'Pond Jockey Swarm': {
        'Stats': {'Description': 'Teens regularly dump boxes of these freshwater shrimp into Skunk Pond as a prank, and now they dominate the ecosystem. They drop pond jockey meat on death.', 'Tier': 3, 'Health': 1000, 'Weaknesses': {'Salty': 15}, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 70, 'StunCooldown': '5 sec'},
        'Combat': {'Aggression': 'Neutral', 'Attacks': {'Melee Swipe': {'Damage': 120, 'DamageType': 'Generic'}, 'Mini Swarmers': {'Damage': 80, 'DamageType': 'Generic'}}, 'InflictedDamageTypes': ['Generic'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Algae (0-2)', 'Raw Pond Jockey Meat (1)'], 'Rare': ['Algae (0-1)', 'Raw Pond Jockey Meat (0-4)']},
        'Spawns': {'Environments': ['Bridge', 'Gnarly Grotto', 'Skunk Pond'], 'MixRs': None},
    },
    'Ancient Pond Jockey Swarm': {
        'Stats': {'Description': 'A thousand generations in The Abyss have made these shrimp tougher and stranger than ever. They drop pond jockey meat on death.', 'Tier': 3, 'Health': 1200, 'Weaknesses': {'Salty': 15}, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 70, 'StunCooldown': '5 sec'},
        'Combat': {'Aggression': 'Neutral', 'Attacks': {'Melee Swipe': {'Damage': 132, 'DamageType': 'Generic'}, 'Mini Swarmers': {'Damage': 88, 'DamageType': 'Generic'}}, 'InflictedDamageTypes': ['Generic'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Algae (0-2)', 'Raw Pond Jockey Meat (1)'], 'Rare': ['Algae (0-2)', 'Raw Pond Jockey Meat (0-4)']},
        'Spawns': {'Environments': ['Abyssal Galleries', 'Monitoring Station', 'Rocky Chamber', 'Touchdown Zone'], 'MixRs': None},
    },
    'Garter Snake': {
        'Stats': {'Description': None, 'Tier': 5, 'Health': None, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Neutral', 'Attacks': {'Bite': {'Damage': 1000, 'DamageType': 'Smashing'}}, 'InflictedDamageTypes': ['Generic'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Snake Scale'], 'Rare': None},
        'Spawns': {'Environments': ['Croquet Court'], 'MixRs': None},
    },
    'Water Flea': {
        'Stats': {'Description': 'Ghoulish creatures that floats in bodies of water, looking for prey. Drops water flea meat on death.', 'Tier': 1, 'Health': 50, 'Weaknesses': {'Salty': 50, 'Stabbing': 50}, 'Resistances': {'Fresh': 25, 'Slashing': 50}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 75, 'StunCooldown': 5},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Bite': {'Damage': 20, 'DamageType': 'Stabbing'}}, 'InflictedDamageTypes': ['Stabbing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': 'Water Flea Meat (1)', 'Rare': 'Algae (0-4)'},
        'Spawns': {'Environments': ['Gnarly Bark', 'Skunk Pond', 'Bridge'], 'MixRs': None},
    },
    'Red Soldier Ant': {
        'Stats': {'Description': 'Angry soldiers with large mandibles that defend turf in the dry grasslands and various anthills. Can drop acid gland, red ant head, red ant mandibles, and red ant part on death.', 'Tier': 1, 'Health': 320, 'Weaknesses': {'Spicy': 25, 'Stabbing': 25}, 'Resistances': {'Slashing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': ['Eyes'], 'StunThreshold': 50, 'StunCooldown': '5 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Bite': {'Damage': 30, 'DamageType': 'Chopping'}, '3-Combo Bite': {'Damage': 25, 'DamageType': 'Chopping'}, 'Charged Bite': {'Damage': 55, 'DamageType': 'Chopping'}, 'Stunning Bite': {'Damage': 30, 'DamageType': 'Chopping'}}, 'InflictedDamageTypes': ['Chopping'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Acid Gland (0-2)', 'Red Ant Head (0-1)', 'Red Ant Mandibles (0-2)', 'Red Ant Part (1-2)'], 'Rare': ['Acid Gland (0-1)', 'Red Ant Part (0-3)']},
        'Spawns': {'Environments': ['Entrance Area', 'Fire Pit', 'Picnic Table Area', 'Red Anthills', 'Snackbar Front Area', 'War-Torn Anthill'], 'MixRs': None},
    },
    'Lawn Mite': {
        'Stats': {'Description': 'Small furry bugs with a big bite and impressive jumps. Drops brilliant red mite fuzz on death.', 'Tier': 1, 'Health': 41, 'Weaknesses': {'Stabbing': 25}, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 'N/A', 'StunCooldown': 'N/A'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Jump': {'Damage': 15, 'DamageType': 'Smashing'}}, 'InflictedDamageTypes': ['Smashing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Mite Fang (0-1)', 'Mite Fuzz (1)'], 'Rare': ['Mite Fang (0-1)', 'Mite Fuzz (0-2)']},
        'Spawns': {'Environments': ['Ceremony Area', 'Croquet Court', 'Entrance Area', 'Fire Pit', 'Greenhouse Surroundings', 'Ice Cream Cart Surroundings', 'Minor Caves', 'Ominent Onboarding Facility', 'Pergola Area', 'Picnic Table Area', 'Pine Hill', 'Snackbar Front Area'], 'MixRs': None},
    },
    'Larva': {
        'Stats': {'Description': 'Hostile and tough, this creature is always hunting for its next meal. Can drop its acid gland and larva spike on death.', 'Tier': 1, 'Health': 200, 'Weaknesses': {'Slashing': 25}, 'Resistances': {'Smashing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 25, 'StunCooldown': '5 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Bite': {'Damage': 35, 'DamageType': 'Chopping'}, 'Combo Bite': {'Damage': 30, 'DamageType': 'Chopping'}, 'Charged Bite': {'Damage': 40, 'DamageType': 'Chopping'}}, 'InflictedDamageTypes': ['Chopping'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Acid Gland (0-1)', 'Larva Spike (1)'], 'Rare': ['Acid Gland (0-2)', 'Larva Spike (0-3)']},
        'Spawns': {'Environments': ['Bridge', 'Ceremony Area', 'Croquet Court', 'Entrance Area', 'Fire Pit', 'Ice Cream Cart Surroundings', 'Minor Caves', 'Pergola Area', 'Picnic Table Area', 'Pine Hill', 'Pumpkin Patch', 'Skunk Pond', 'Snackbar Front Area', 'Statue Area'], 'MixRs': None},
    },
    'Orb Weaver Jr.': {
        'Stats': {'Description': 'Nimble, aggressive juvenile arachnids often found close to mommy. Can drop spider chunk and web fiber on death.', 'Tier': 1, 'Health': 440, 'Weaknesses': {'Spicy': 30}, 'Resistances': {'Fresh': 25, 'Stabbing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Chill': 25, 'Venom': 50}, 'BuildupDamageResistance': {'Venom': 50}, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 50, 'StunCooldown': '5 sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Bite': {'Damage': 35, 'DamageType': 'Stabbing'}, '3-Combo Bite': {'Damage': 30, 'DamageType': 'Stabbing'}, 'Charged Bite': {'Damage': 50, 'DamageType': 'Stabbing'}}, 'InflictedDamageTypes': ['Stabbing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Orb Weaver Chunk (1-2)', 'Web Fiber (0-2)'], 'Rare': None},
        'Spawns': {'Environments': ['Bridge', 'Boom Stick Stash', 'Ceremony Area', 'Entrance Area', 'Fire Pit', 'Greenhouse', 'Greenhouse Surroundings', 'Ice Cream Cart Surroundings', 'Orb Weaver Cave', 'Pergola Area', 'Picnic Table Area', 'Pine Hill', 'Pumpkin Patch', 'Snackbar Front Area', 'Spider Den Anthill', 'Veggie Garden'], 'MixRs': None},
    },
    'Spiderling': {
        'Stats': {'Description': 'Angry little baby spiders found wherever adults roam. Drops web fiber on death.', 'Tier': 1, 'Health': 90, 'Weaknesses': {'Spicy': 50}, 'Resistances': {'Fresh': 25, 'Stabbing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Chill': 25, 'Venom': 50}, 'BuildupDamageResistance': {'Venom': 50}, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 20, 'StunCooldown': '5 sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Bite': {'Damage': 25, 'DamageType': 'Stabbing'}}, 'InflictedDamageTypes': ['Stabbing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Web Fiber (1)'], 'Rare': ['Orb Weaver Chunk (0-1)', 'Web Fiber (0-2)']},
        'Spawns': {'Environments': ['Ceremony Area', 'Croquet Court', 'Entrance Area', 'Fire Pit', 'Ice Cream Cart Surroundings', 'Pergola Area', 'Picnic Table Area', 'Pine Hill', 'Pumpkin Patch', 'Skunk Pond', 'Snackbar Front Area', 'Spider Den Anthill'], 'MixRs': None},
    },
    'C.K.U.': {
        'Stats': {'Description': 'A battered Catch and Kill Unit found patrolling the depths of The Abyss.', 'Tier': 1, 'Health': 600, 'Weaknesses': {'Smashing': 15}, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': ['Chill', 'Sizzle', 'Venom', 'Woozy'], 'Weakpoints': ['Back'], 'StunThreshold': 60, 'StunCooldown': '2 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Pincher Hit': {'Damage': 28, 'DamageType': 'Busting'}, 'Knife Stab': {'Damage': 28, 'DamageType': 'Busting'}, '3-Hit Combos': {'Damage': 25, 'DamageType': 'Busting'}}, 'InflictedDamageTypes': ['Busting'], 'InflictedStatusEffects': ['Infection (Knife Stab & 3-Hit Combo)']},
        'Drops': {'Standard': ['Raw Pond Jockey Meat (0-1)', "Roby's Scrap Parts (1-3)", "Roby's Diode (0-2)"], 'Rare': ['Raw Pond Jockey Meat (0-1)', "Roby's Scrap Parts (0-3)"]},
        'Spawns': {'Environments': ['Monitoring Station', 'Rocky Chamber'], 'MixRs': None},
    },
    'Mosquito': {
        'Stats': {'Description': 'Bloodsucking vultures of the skies near bodies of water, especially around the pond. Can drop mosquito beak and mosquito blood sack on death.', 'Tier': 2, 'Health': 500, 'Weaknesses': {'Fresh': 50, 'Slashing': 25}, 'Resistances': {'Smashing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 30, 'StunCooldown': '12 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Poke': {'Damage': 60, 'DamageType': 'Stabbing'}, 'ComboPoke': {'Damage': 45, 'DamageType': 'Stabbing'}, 'LoopDivebomb': {'Damage': 70, 'DamageType': 'Stabbing'}}, 'InflictedDamageTypes': ['Stabbing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Mosquito Beak (1)', 'Mosquito Blood Sack (When Filled)'], 'Rare': ['Mosquito Beak (0-2)', 'Mosquito Blood Sack (0-1)']},
        'Spawns': {'Environments': ['Ceremony Area', 'Croquet Court', 'Entrance Area', 'Greenhouse', 'Greenhouse Surroundings', 'Ice Cream Cart Surroundings', 'Picnic Table Area', 'Pine Hill', 'Pumpkin Patch', 'Snackbar Front Area', 'Statue Area', 'Veggie Garden'], 'MixRs': None},
    },
    'Stinkbug': {
        'Stats': {'Description': 'An invasive species found around the park. Watch out for toxic clouds. Can drop stinkbug gas sack and stinkbug part on death.', 'Tier': 2, 'Health': 800, 'Weaknesses': {'Fresh': 25, 'Stabbing': 25}, 'Resistances': {'Smashing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': ['Woozy'], 'Weakpoints': None, 'StunThreshold': 75, 'StunCooldown': '5 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Bite': {'Damage': 50, 'DamageType': 'Chopping'}, 'Gas Leap': {'Damage': 65, 'DamageType': 'Smashing'}}, 'InflictedDamageTypes': ['Chopping', 'Smashing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Stinkbug Gas Sack (0-2)', 'Stinkbug Part (2-5)'], 'Rare': ['Stinkbug Gas Sack (0-2)', 'Stinkbug Part (0-3)']},
        'Spawns': {'Environments': ['Ceremony Area', 'Croquet Court', 'Fire Pit', 'Gnarly Bark', 'Greenhouse', 'Greenhouse Surroundings', 'Ice Cream Cart Surroundings', 'Pergola Area', 'Pine Hill', 'Pumpkin Patch', 'Snackbar Front Area', 'Veggie Garden'], 'MixRs': None},
    },
    'Orb Weaver': {
        'Stats': {'Description': 'Bright yellow and black arachnids that hunt in areas across the park. Can drop orb weaver chunks, orb weaver fangs, and web fiber on death.', 'Tier': 2, 'Health': 700, 'Weaknesses': {'Spicy': 25}, 'Resistances': {'Fresh': 25, 'Stabbing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Chill': 25, 'Venom': 50}, 'BuildupDamageResistance': {'Venom': 50}, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 75, 'StunCooldown': '5 sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Bite': {'Damage': 50, 'DamageType': 'Stabbing'}, '3-Combo Bite': {'Damage': 30, 'DamageType': 'Stabbing'}, 'Charged Bite': {'Damage': 65, 'DamageType': 'Stabbing'}, 'Web Throw': {'Damage': 40, 'DamageType': 'Smashing'}}, 'InflictedDamageTypes': ['Smashing', 'Stabbing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Orb Weaver Chunk (2-5)', 'Orb Weaver Fang (0-2)', 'Web Fiber (0-4)'], 'Rare': ['Orb Weaver Chunk (0-2)', 'Web Fiber (0-1)']},
        'Spawns': {'Environments': ['Boom Stick Stash', 'Bridge', 'Ceremony Area', 'Croquet Court', 'Entrance Area', 'Fire Pit', 'Greenhouse', 'Greenhouse Surroundings', 'Ice Cream Cart Surroundings', 'Pergola Area', 'Picnic Table Area', 'Pine Hill', 'Pumpkin Patch', 'Skunk Pond', 'Veggie Garden'], 'MixRs': None},
    },
    'Bombardier Beetle': {
        'Stats': {'Description': 'A beetle with a big blasting booty that patrols the park. A highly volatile boiling gland and bombardier part can be dropped on death.', 'Tier': 2, 'Health': 700, 'Weaknesses': {'Fresh': 30, 'Slashing': 15}, 'Resistances': {'Spicy': 50, 'Smashing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': ['Sizzle'], 'Weakpoints': ['Rump'], 'StunThreshold': 75, 'StunCooldown': '5 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Bite': {'Damage': 30, 'DamageType': 'Stabbing'}, 'Close-Range Spray': {'Damage': 20, 'DamageType': 'Sizzling'}, 'Ranged Shot': {'Damage': 35, 'DamageType': 'Sizzling'}, '3 Upwards Shot': {'Damage': 35, 'DamageType': 'Sizzling'}}, 'InflictedDamageTypes': ['Sizzling', 'Stabbing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Boiling Gland (0-1)', 'Bombardier Part (1-3)'], 'Rare': ['Blistering Boiler (0-1)', 'Boiling Gland (0-1)', 'Bombardier Part (0-6)']},
        'Spawns': {'Environments': ['Ceremony Area', 'Croquet Court', 'Entrance Area', 'Fire Pit', 'Gnarly Bark', 'Greenhouse', 'Ice Cream Cart Surroundings', 'Pergola Area', 'Picnic Table Area', 'Pumpkin Patch', 'Snackbar Front Area'], 'MixRs': None},
    },
    'Northern Scorpling': {
        'Stats': {'Description': "A hatchling northern scorpion still in its first instar. Small, but deadly if you're not careful. Can drop northern scorpion chunks on death.", 'Tier': 2, 'Health': 200, 'Weaknesses': {'Smashing': 25}, 'Resistances': {'Fresh': 50, 'Slashing': 50}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Venom': 50}, 'BuildupDamageResistance': {'Venom': 50}, 'BuildupImmunities': ["Chill"], 'Weakpoints': None, 'StunThreshold': 20, 'StunCooldown': '5 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Claw Slash': {'Damage': 30, 'DamageType': 'Stabbing'}}, 'InflictedDamageTypes': ['Stabbing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Northern Scorpion Chunk (1-2)'], 'Rare': ['Northern Scorpion Chunk (0-1)']},
        'Spawns': {'Environments': ['Axl Fight', 'Ceremony Area', 'Croquet Court', 'Entrance Area', 'Fire Pit', 'Greenhouse', 'Ice Cream Cart', 'Ice Cream Cart Surroundings', 'Minor Caves', 'Pergola Area', 'Picnic Table Area', 'Pine Hill', 'Pumpkin Patch', 'Pinch Whacker Cave', 'Snackbar Front Area'], 'MixRs': None},
    },
    'Northern Scorpion': {
        'Stats': {'Description': 'A burrowing scorpion with pincers and a stinger. On death, it may drop its killing tools as well as northern scorpion chunks.', 'Tier': 2, 'Health': 875, 'Weaknesses': {'Smashing': 25}, 'Resistances': {'Fresh': 50, 'Slashing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Venom': 50}, 'BuildupDamageResistance': {'Venom': 50}, 'BuildupImmunities': ['Chill'], 'Weakpoints': ['Rump', 'Stinger'], 'StunThreshold': 75, 'StunCooldown': '5 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'2-Hit Combo': {'Damage': 28, 'DamageType': 'Stabbing'}, '4-Hit Combo': {'Damage': 35, 'DamageType': 'Stabbing'}, 'Claw Slam': {'Damage': 72, 'DamageType': 'Stabbing'}, 'Burrow Strike': {'Damage': 90, 'DamageType': 'Stabbing'}}, 'InflictedDamageTypes': ['Stabbing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Northern Scorpion Chunk (2-5)', 'Northern Scorpion Pincer (0-1)', 'Northern Scorpion Stinger (0-1)', 'Scorpion Venom (0-4)'], 'Rare': ['Northern Scorpion Chunk (0-3)', 'Northern Scorpion Pincer (0-1)', 'Scorpion Venom (0-1)', 'Stabby Stinger (0-1)']},
        'Spawns': {'Environments': ['Axl Fight', 'Ceremony Area', 'Croquet Court', 'Greenhouse', 'Entrance Area', 'Ice Cream Cart Surroundings', 'Minor Caves', 'Pine Hill', 'Pumpkin Patch', 'Snackbar Front Area'], 'MixRs': None},
    },
    'Northern Scorpion Jr.': {
        'Stats': {'Description': 'A young burrowing northern scorpion raring for a fight. May drop northern scorpion chunks on death.', 'Tier': 2, 'Health': 600, 'Weaknesses': {'Smashing': 25}, 'Resistances': {'Fresh': 50, 'Slashing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Venom': 50}, 'BuildupDamageResistance': {'Venom': 50}, 'BuildupImmunities': ['Chill'], 'Weakpoints': ['Rump', 'Stinger'], 'StunThreshold': 50, 'StunCooldown': '5 sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'2-Hit Combo': {'Damage': 28, 'DamageType': 'Stabbing'}, '4-Hit Combo': {'Damage': 35, 'DamageType': 'Stabbing'}, 'Claw Slam': {'Damage': 55, 'DamageType': 'Stabbing'}, 'Burrow Strike': {'Damage': 60, 'DamageType': 'Stabbing'}}, 'InflictedDamageTypes': ['Stabbing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Northern Scorpion Chunk (1-2)', 'Scorpion Venom (0-2)'], 'Rare': ['Northern Scorpion Chunk (0-3)']},
        'Spawns': {'Environments': ['Axl Fight', 'Ceremony Area', 'Croquet Court', 'Entrance Area', 'Fire Pit', 'Greenhouse', 'Ice Cream Cart', 'Ice Cream Cart Surroundings', 'Minor Caves', 'Pergola Area', 'Picnic Table Area', 'Pine Hill', 'Pinch Whacker Stash', 'Snackbar Front Area'], 'MixRs': None},
    },
    'Cockroach Queen': {
        'Stats': {'Description': 'A large and especially tough Cockroach matriarch, ready to defend herself if provoked.', 'Tier': 2, 'Health': 1650, 'Weaknesses': None, 'Resistances': {'Fresh': 50, 'Spicy': 50}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Chill': 50, 'Venom': 75}, 'BuildupDamageResistance': {'Venom': 50}, 'BuildupImmunities': ['Sizzle', 'Woozy', 'Gas Hazard'], 'Weakpoints': None, 'StunThreshold': 90, 'StunCooldown': '20 sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Bite': {'Damage': 50, 'DamageType': 'Stabbing'}, '3-Hit Combo Bite': {'Damage': 50, 'DamageType': 'Stabbing'}, 'Side Kick': {'Damage': 45, 'DamageType': 'Stabbing'}, 'Body Slam': {'Damage': 60, 'DamageType': 'Smashing'}, 'Acid Spray': {'Damage': 50, 'DamageType': 'Sizzling'}, 'Headless Ram': {'Damage': 45, 'DamageType': 'Stabbing'}, 'Headless Spray': {'Damage': 30, 'DamageType': 'Sizzling'}}, 'InflictedDamageTypes': ['Sizzling', 'Smashing', 'Stabbing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Roach Chunk (4-9)', 'Roach Head (1)', 'Roach Milk (2-4)', 'Rotten Food (0-1)', 'Spoiled Meat (0-1)'], 'Rare': ['Apple Bits (0-1)', 'Billy Hog Bite (0-1)', 'Cookie Sandwich Bits (0-1)', 'Everlasting Hogstopper (0-1)', 'Fresh Apple Bits (0-1)', 'Fresh Billy Hog Bite (0-1)', 'Fresh Cookie Sandwich Bits (0-1)', 'Roach Chunk (0-3)']},
        'Spawns': {'Environments': ['Fire Pit', 'Gnarly Grotto', 'Minor Caves', 'Toxic Anthill'], 'MixRs': None},
    },
    'Diving Bell Spider': {
        'Stats': {'Description': 'A swimming arachnid that weaves silk bubble air pockets beneath the surface of the pond. Can drop diving bell spider chunk and web fiber on death.', 'Tier': 2, 'Health': 150, 'Weaknesses': {'Salty': 50, 'Slashing': 50}, 'Resistances': {'Fresh': 25, 'Stabbing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 'N/A', 'StunCooldown': 'N/A'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Bite': {'Damage': 50, 'DamageType': 'Stabbing'}, 'Charged Bite': {'Damage': 68, 'DamageType': 'Stabbing'}}, 'InflictedDamageTypes': ['Stabbing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Diving Bell Spider Chunk (1)'], 'Rare': ['Diving Bell Spider Chunk (0-2)', 'Web Fiber (0-5)']},
        'Spawns': {'Environments': ['Bridge', 'Gnarly Grotto', 'Rocky Chamber', 'Skunk Pond'], 'MixRs': None},
    },
    'SAUC.R': {
        'Stats': {'Description': 'This special edition SAUC.R is equipped with a load of Sir ChaCha hot sauce to spread spicy goodness in the depths of The Abyss.', 'Tier': 2, 'Health': 700, 'Weaknesses': {'Sour': 30, 'Salty': 15}, 'Resistances': {'Slashing': 25, 'Stabbing': 50}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': ['Chill', 'Sizzle', 'Venom', 'Woozy'], 'Weakpoints': ['Back'], 'StunThreshold': 60, 'StunCooldown': '2 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Pincher Hit': {'Damage': 40, 'DamageType': 'Busting'}, 'Spicy Shot': {'Damage': 60, 'DamageType': 'Sizzling'}}, 'InflictedDamageTypes': 'Sizzling (Spicy Shot)', 'InflictedStatusEffects': None},
        'Drops': {'Standard': ["Roby's Scrap Parts (1-3)", "Roby's Diode (0-2)", 'Spicy Shard (0-2)'], 'Rare': ["Roby's Scrap Parts (1-3)", 'Spicy Shard (0-2)']},
        'Spawns': {'Environments': ['Monitoring Station'], 'MixRs': None},
    },
    'CHOP.R': {
        'Stats': {'Description': "Formerly a squad of janitorial and fry cook robots for Roby's, this fleet now patrols science labs of The Abyss. Drops raw science on defeat.", 'Tier': 2, 'Health': 600, 'Weaknesses': {'Sour': 30, 'Salty': 15}, 'Resistances': {'Slashing': 25, 'Stabbing': 50}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': ['Chill', 'Sizzle', 'Venom', 'Woozy'], 'Weakpoints': ['Back'], 'StunThreshold': 60, 'StunCooldown': '2 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Spatula Hit': {'Damage': 40, 'DamageType': 'Busting'}, 'Knife Stab': {'Damage': 40, 'DamageType': 'Busting'}, '3-Hit Combos': {'Damage': 35, 'DamageType': 'Busting'}}, 'InflictedDamageTypes': ['Busting'], 'InflictedStatusEffects': ['Infection (Knife Stab & 3-Hit Combo)']},
        'Drops': {'Standard': ['Cooked Tadpole Meat (0-1)', 'Pond Jockey Roast (0-1)', "Roby's Scrap Parts (1-3)", "Roby's Diode (0-2)"], 'Rare': ["Roby's Scrap Parts (0-3)"]},
        'Spawns': {'Environments': ['Monitoring Station', 'Rocky Chamber'], 'MixRs': None},
    },
    'Wolf Spider': {
        'Stats': {'Description': 'A ferocious hunter that prowls the park at night. Can drop wolf spider chunks, wolf spider fangs, and spider venom on death.', 'Tier': 3, 'Health': 1500, 'Weaknesses': {'Spicy': 50}, 'Resistances': {'Fresh': 50, 'Smashing': 25, 'Stabbing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Chill': 50, 'Venom': 75}, 'BuildupDamageResistance': {'Venom': 90}, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 90, 'StunCooldown': '20 sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Bite': {'Damage': 65, 'DamageType': 'Smashing'}, 'Charged Bite': {'Damage': 80, 'DamageType': 'Smashing'}, 'Jump Attack': {'Damage': 95, 'DamageType': 'Smashing'}, 'Riposte': {'Damage': 65, 'DamageType': 'Smashing'}}, 'InflictedDamageTypes': ['Smashing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Spider Venom (0-4)', 'Wolf Spider Chunk (3-6)', 'Wolf Spider Fang (0-2)'], 'Rare': ['Wolf Spider Chunk (0-1)']},
        'Spawns': {'Environments': ['Ceremony Area', 'Fire Pit', 'Gnarly Bark', 'Gnarly Grotto', 'Greenhouse', 'Greenhouse Surroundings', 'Ice Cream Cart Surroundings', 'Pergola Area', 'Picnic Table Area', 'Pine Hill', 'Pumpkin Patch', 'Veggie Garden'], 'MixRs': None},
    },
    'Praying Mantis Nymph': {
        'Stats': {'Description': 'A fledgeling assassin sporting grassy camouflage. Can drop praying mantis claw, chunk, and even a head on death.', 'Tier': 3, 'Health': 1400, 'Weaknesses': {'Fresh': 25, 'Slashing': 25}, 'Resistances': {'Spicy': 50, 'Smashing': 25, 'Stabbing': 50}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Chill': 25, 'Sizzle': 50}, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': ['Eyes'], 'StunThreshold': 90, 'StunCooldown': '20 sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Slash': {'Damage': 75, 'DamageType': ['Chopping', 'Slashing']}, '3-Hit Combo Slash': {'Damage': 75, 'DamageType': ['Chopping', 'Slashing']}, 'Charged Strike': {'Damage': 100, 'DamageType': ['Chopping', 'Slashing']}, 'Pounce': {'Damage': 90, 'DamageType': ['Chopping', 'Slashing']}, 'Vertical Shockwave': {'Damage': 85, 'DamageType': ['Chopping', 'Slashing']}}, 'InflictedDamageTypes': ['Chopping', 'Slashing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Praying Mantis Chunk (2-6)', 'Praying Mantis Claw (0-2)', 'Praying Mantis Head (0-1)'], 'Rare': ['Cleaving Claw (0-1)', 'Praying Mantis Chunk (0-9)']},
        'Spawns': {'Environments': ['Ceremony Area', 'Croquet Court', 'Entrance Area', 'Gnarly Bark', 'Greenhouse Surroundings', 'Ice Cream Cart Surroundings', 'Pergola Area', 'Pine Hill', 'Pumpkin Patch', 'Skunk Pond', 'Snackbar Front Area', 'Statue Area', 'Veggie Garden'], 'MixRs': None},
    },
    'Black Soldier Ant': {
        'Stats': {'Description': 'Guards areas with high human resources and their home, the black ant hill. Can drop black ant head, black ant mandibles, and black ant part on death.', 'Tier': 3, 'Health': 680, 'Weaknesses': {'Spicy': 25, 'Water': 100, 'Stabbing': 25}, 'Resistances': {'Sour': 75, 'Slashing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': ['Tang'], 'Weakpoints': ['Eyes'], 'StunThreshold': 50, 'StunCooldown': '5 sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'3-Combo Bite': {'Damage': 55, 'DamageType': 'Chopping'}, 'Charged Bite': {'Damage': 85, 'DamageType': 'Chopping'}, 'Stunning Bite': {'Damage': 60, 'DamageType': 'Chopping'}, 'Tang Spit': {'Damage': 80, 'DamageType': 'Sour'}}, 'InflictedDamageTypes': ['Chopping', 'Sour'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Black Ant Head (0-1)', 'Black Ant Mandibles (1-2)', 'Black Ant Part (0-2)'], 'Rare': ['Black Ant Head (0-1)', 'Black Ant Mandibles (0-1)', 'Black Ant Part (0-3)']},
        'Spawns': {'Environments': ['Black Anthills', 'Carrot Cave', 'Gnarly Bark', 'Pergola Area', 'Greenhouse', 'Greenhouse Surroundings', 'Pumpkin Patch', 'Veggie Garden'], 'MixRs': None},
    },
    'Pincher Earwig': {
        'Stats': {'Description': 'A nocturnal pest that occasionally stalks prey in pairs. Can drop its pinching pincers, head, and earwig parts when killed.', 'Tier': 3, 'Health': 1100, 'Weaknesses': {'Sour': 25}, 'Resistances': {'Spicy': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 75, 'StunCooldown': '4 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'3-Hit Combo': {'Damage': 55, 'DamageType': 'Chopping'}, '5-Hit Combo': {'Damage': 55, 'DamageType': 'Chopping'}, 'Charged Pinch': {'Damage': 90, 'DamageType': 'Chopping'}}, 'InflictedDamageTypes': ['Chopping'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Earwig Head (0-1)', 'Earwig Part (2-4)', 'Earwig Pincer (0-2)'], 'Rare': ['Earwig Part (0-4)', 'Earwig Pincer (0-1)', 'Pincer Pincher (0-1)']},
        'Spawns': {'Environments': ['Bridge', 'Gnarly Grotto', 'Greenhouse Surroundings', 'Minor Caves', 'O.R.C. Stashes', 'Pergola Area', 'Pumpkin Patch', 'Scarecrow', 'Sinkhole Anthill', 'Veggie Garden'], 'MixRs': None},
    },
    'Rust Beetle': {
        'Stats': {'Description': 'A relative of the bombardier beetle with a pyromaniac bent. Can drop rust beetle parts and the highly volatile boiling gland on death.', 'Tier': 3, 'Health': 938, 'Weaknesses': {'Water': 100, 'Slashing': 25}, 'Resistances': {'Sour': 75, 'Stabbing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Sizzle': 50}, 'BuildupDamageResistance': None, 'BuildupImmunities': ['Tang'], 'Weakpoints': ['Rump'], 'StunThreshold': 75, 'StunCooldown': '5 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Bite': {'Damage': 40, 'DamageType': 'Stabbing'}, 'Close-Range Spray': {'Damage': 30, 'DamageType': 'Sour'}, 'Ranged Shot': {'Damage': 45, 'DamageType': 'Sour'}, '3 Upwards Shot': {'Damage': 45, 'DamageType': 'Sour'}}, 'InflictedDamageTypes': ['Sour', 'Stabbing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Boiling Gland (0-1)', 'Rust Beetle Parts (1-3)'], 'Rare': ['Boiling Gland (0-1)', 'Rust Beetle Parts (0-6)']},
        'Spawns': {'Environments': ['Gnarly Bark', 'Greenhouse', 'Greenhouse Surroundings', 'Minor Caves', 'Pumpkin Patch', 'Sinkhole Anthill', 'Wither Sting Stash'], 'MixRs': None},
    },
    'Wasp': {
        'Stats': {'Description': 'An aggressive winged creature. Can drop wasp shells, wasp legs, and pollen.', 'Tier': 3, 'Health': 1075, 'Weaknesses': {'Salty': 50}, 'Resistances': {'Slashing': 25, 'Explosive': 50, 'Stabbing': 50}, 'BuildupWeaknesses': None, 'BuildupResistances': ['Gas Hazard'], 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 100, 'StunCooldown': '20 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Sting': {'Damage': 40, 'DamageType': 'Stabbing'}, 'Charged Sting': {'Damage': 70, 'DamageType': 'Stabbing'}, 'Stinger Shot': {'Damage': 50, 'DamageType': 'Smashing'}}, 'InflictedDamageTypes': ['Stabbing', 'Smashing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Pollen (0-4)', 'Wasp Leg (0-2)', 'Wasp Shell (1-5)'], 'Rare': ['Pollen (0-1)', 'Wasp Leg (0-2)', 'Wasp Shell (0-1)']},
        'Spawns': {'Environments': ['Bridge', 'Gnarly Bark', 'Greenhouse', 'Greenhouse Surroundings', 'Pumpkin Patch', 'Veggie Garden'], 'MixRs': None},
    },
    'Wasp Drone': {
        'Stats': {'Description': 'A nearly identical version of wasp that provides healing backup. Hangs out in the garden. Can drop wasp shells, wasp legs, and pollen.', 'Tier': 3, 'Health': 1075, 'Weaknesses': {'Salty': 50}, 'Resistances': {'Spicy': 25, 'Slashing': 25, 'Explosive': 50, 'Stabbing': 50}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 100, 'StunCooldown': '20 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Sting': {'Damage': 40, 'DamageType': 'Stabbing'}, 'Stinger Shot': {'Damage': 50, 'DamageType': 'Smashing'}}, 'InflictedDamageTypes': ['Stabbing', 'Smashing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Pollen (0-4)', 'Wasp Leg (0-2)', 'Wasp Shell (1-5)'], 'Rare': ['Pollen (0-1)', 'Wasp Leg (0-2)', 'Wasp Shell (0-1)']},
        'Spawns': {'Environments': ['Bridge', 'Gnarly Bark', 'Greenhouse', 'Greenhouse Surroundings', 'Pumpkin Patch', 'Veggie Garden'], 'MixRs': None},
    },
    'Whipper Earwig': {
        'Stats': {'Description': 'A nocturnal pest that occasionally stalks prey in pairs. Can drop its pinching pincers, head, and earwig parts when killed.', 'Tier': 3, 'Health': 1300, 'Weaknesses': {'Sour': 25}, 'Resistances': {'Spicy': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 75, 'StunCooldown': '4 sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'3-Hit Combo': {'Damage': 55, 'DamageType': 'Chopping'}, '5-Hit Combo': {'Damage': 55, 'DamageType': 'Chopping'}, 'Charged Pinch': {'Damage': 90, 'DamageType': 'Chopping'}, 'Tail Whip': {'Damage': 55, 'DamageType': 'Chopping'}, 'Rock Throw': {'Damage': 70, 'DamageType': 'Smashing'}}, 'InflictedDamageTypes': ['Chopping', 'Smashing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Earwig Head (0-1)', 'Earwig Part (2-4)', 'Earwig Pincer (0-2)'], 'Rare': ['Earwig Part (0-4)', 'Earwig Pincer (0-1)', 'Pincer Pincher (0-1)']},
        'Spawns': {'Environments': ['Bridge', 'Gnarly Grotto', 'Boom Stick Stash', 'Greenhouse Surroundings', 'Minor Caves', 'Pergola Area', 'Pumpkin Patch', 'Scarecrow', 'Veggie Garden'], 'MixRs': None},
    },
    'Striped Bark Scorpling': {
        'Stats': {'Description': 'A newly hatched striped bark scorpion, deadly when they swarm in packs. Can drop striped scorpion chunks on death.', 'Tier': 3, 'Health': 300, 'Weaknesses': {'Smashing': 15}, 'Resistances': {'Fresh': 50, 'Slashing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Venom': 50}, 'BuildupDamageResistance': {'Venom': 50}, 'BuildupImmunities': ['Chill'], 'Weakpoints': None, 'StunThreshold': 30, 'StunCooldown': '5 sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Claw Slash': {'Damage': 70, 'DamageType': 'Stabbing'}}, 'InflictedDamageTypes': ['Stabbing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Striped Scorpion Chunk (1)'], 'Rare': ['Striped Scorpion Chunk (0-2)']},
        'Spawns': {'Environments': ['Gnarly Bark', 'Gnarly Grotto'], 'MixRs': None},
    },
    'Striped Bark Scorpion Jr.': {
        'Stats': {'Description': 'A young striped bark scorpion that burrows to ambush prey. May drop striped scorpion chunks and scorpion venom on death.', 'Tier': 3, 'Health': 900, 'Weaknesses': {'Smashing': 15}, 'Resistances': {'Fresh': 50, 'Slashing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Venom': 50}, 'BuildupDamageResistance': {'Venom': 50}, 'BuildupImmunities': ['Chill'], 'Weakpoints': ['Rump', 'Stinger'], 'StunThreshold': 60, 'StunCooldown': '5 sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'2-Hit Combo': {'Damage': 85, 'DamageType': 'Stabbing'}, '4-Hit Combo': {'Damage': 68, 'DamageType': 'Stabbing'}, 'Claw Slam': {'Damage': 122, 'DamageType': 'Stabbing'}, 'Burrow Strike': {'Damage': 145, 'DamageType': 'Stabbing'}, 'Tail Whip': {'Damage': 140, 'DamageType': 'Stabbing'}}, 'InflictedDamageTypes': ['Stabbing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Striped Scorpion Chunk (1)'], 'Rare': ['Striped Scorpion Chunk (0-3)', 'Scorpion Venom (0-2)']},
        'Spawns': {'Environments': ['Gnarly Bark', 'Gnarly Grotto', 'Pergola Area'], 'MixRs': None},
    },
    'Tiger Mosquito': {
        'Stats': {'Description': 'An even deadlier version of the common mosquito. Can drop blood sacks and tiger mosquito beaks', 'Tier': 3, 'Health': 850, 'Weaknesses': {'Fresh': 50, 'Slashing': 25}, 'Resistances': {'Smashing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 30, 'StunCooldown': '12 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': None, 'InflictedDamageTypes': ['Stabbing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Tiger Mosquito Beak (1)', 'Mosquito Blood Sack (When Filled)'], 'Rare': ['Tiger Mosquito Beak (0-2)', 'Mosquito Blood Sack (0-1)']},
        'Spawns': {'Environments': ['Bridge', 'Gnarly Bark', 'Pergola Area', 'Skunk Pond'], 'MixRs': None},
    },
    'Tick': {
        'Stats': {'Description': 'A bloodthirsty arachnid. Can drop a tick fang.', 'Tier': 3, 'Health': 450, 'Weaknesses': {'Spicy': 30}, 'Resistances': {'Fresh': 50, 'Salty': 50, 'Smashing': 50}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 60, 'StunCooldown': '3 sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Lunge': {'Damage': 85, 'DamageType': 'Smashing'}}, 'InflictedDamageTypes': ['Smashing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Tick Fang (1)'], 'Rare': ['Tick Fang (0-6)', 'Feasting Fangs (1)']},
        'Spawns': {'Environments': ['Bridge', 'Gnarly Bark'], 'MixRs': None},
    },
    'Spiny Water Flea': {
        'Stats': {'Description': 'A spiny version of this ghastly creature that lives in the hostile waters of the pond. Can drop water flea meat and pond moss.', 'Tier': 3, 'Health': None, 'Weaknesses': {'Sour': None, 'Stabbing': None}, 'Resistances': {'Fresh': None, 'Slashing': None}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Angry', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': None, 'Rare': None},
        'Spawns': {'Environments': ['Gnarly Grotto', 'Skunk Pond'], 'MixRs': None},
    },
    'Green Shield Bug': {
        'Stats': {'Description': 'A smelly behemoth that can drop Green Shield Bug Parts and the almighty Super Stink Sack.', 'Tier': 3, 'Health': 2000, 'Weaknesses': {'Fresh': 15, 'Stabbing': 15}, 'Resistances': {'Spicy': 75, 'Smashing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': ['Woozy'], 'Weakpoints': None, 'StunThreshold': 120, 'StunCooldown': '60 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Bite': {'Damage': 100, 'DamageType': None}, 'Gas Leap': {'Damage': 125, 'DamageType': None}, 'Gas Dodge Leap': {'Damage': 45, 'DamageType': None}, 'Charged Ram': {'Damage': 125, 'DamageType': None}}, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Green Shield Bug Parts (2)', 'Super Stink Sack (2-3)'], 'Rare': ['Green Shield Bug Parts (0-4)', 'Super Stink Sack (0-3)', 'Stinkbug Gas Sack (0-1)']},
        'Spawns': {'Environments': ['Bridge', 'Gnarly Bark'], 'MixRs': None},
    },
    'Toe Biter Nymph': {
        'Stats': {'Description': "Recently hatched toe biter offspring. It has no idea how big it's gonna get. Drops toe biter shell on death.", 'Tier': 3, 'Health': 700, 'Weaknesses': {'Spicy': 15}, 'Resistances': {'Fresh': 50, 'Water': 35, 'Slashing': 50}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': {'Venom': 50, 'Woozy': 90}, 'BuildupImmunities': ['Chill'], 'Weakpoints': ['Rump'], 'StunThreshold': 75, 'StunCooldown': '10 sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Sweep': {'Damage': 0, 'DamageType': 'Smashing'}, '3-Hit Combo': {'Damage': 65, 'DamageType': ['Slashing', 'Stabbing']}, 'Charged Slam': {'Damage': 110, 'DamageType': 'Slashing'}}, 'InflictedDamageTypes': ['Smashing', 'Slashing', 'Stabbing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Toe Biter Shell (1-3)'], 'Rare': ['Toe Biter Shell (0-3)']},
        'Spawns': {'Environments': ['Bridge', 'Gnarly Bark', 'Gnarly Grotto', 'Skunk Pond', 'Rocky Chamber', 'Touchdown Zone'], 'MixRs': None},
    },
    'Toe Biter': {
        'Stats': {'Description': "A grown up toe biter, but it still has a way to go before it's as big as papa. Drops toe biter shell and claw on death.", 'Tier': 3, 'Health': 1925, 'Weaknesses': {'Spicy': 15}, 'Resistances': {'Fresh': 50, 'Water': 35, 'Slashing': 50}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': {'Venom': 50, 'Woozy': 90}, 'BuildupImmunities': ['Chill'], 'Weakpoints': ['Rump'], 'StunThreshold': 75, 'StunCooldown': '10 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Sweep': {'Damage': 125, 'DamageType': 'Smashing'}, '5-Hit Combos Walking': {'Damage': 75, 'DamageType': ['Slashing', 'Stabbing']}, '5-Hit Combos Swimming': {'Damage': 65, 'DamageType': ['Slashing', 'Stabbing']}, 'Charged Slam Walking': {'Damage': 150, 'DamageType': 'Slashing'}, 'Charged Slam Swimming': {'Damage': 130, 'DamageType': 'Slashing'}, 'Ranged Clap': {'Damage': 100, 'DamageType': 'Smashing'}}, 'InflictedDamageTypes': ['Smashing', 'Slashing', 'Stabbing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Toe Biter Shell (2-4)', 'Toe Biter Claw (0-1)'], 'Rare': ['Toe Biter Shell (0-4)', 'Toe Biter Claw (0-1)']},
        'Spawns': {'Environments': ['Bridge', 'Gnarly Bark', 'Gnarly Grotto', 'Skunk Pond', 'Rocky Chamber', 'Touchdown Zone'], 'MixRs': None},
    },
    'Striped Bark Scorpion': {
        'Stats': {'Description': 'An aggressive Striped Bark Scorpion that burrows to ambush prey. May drop Striped Scorpion Chunks and Scorpion Venom on death.', 'Tier': 4, 'Health': 1960, 'Weaknesses': {'Smashing': 15}, 'Resistances': {'Fresh': 50, 'Slashing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Venom': 50}, 'BuildupDamageResistance': {'Venom': 75}, 'BuildupImmunities': ['Chill'], 'Weakpoints': ['Rump', 'Stinger'], 'StunThreshold': 120, 'StunCooldown': '4 sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'2-Hit Combo': {'Damage': 105, 'DamageType': 'Stabbing'}, '4-Hit Combo': {'Damage': 88, 'DamageType': 'Stabbing'}, 'Claw Slam': {'Damage': 142, 'DamageType': 'Stabbing'}, 'Burrow Strike': {'Damage': 165, 'DamageType': 'Stabbing'}, 'Tail Whip': {'Damage': 160, 'DamageType': 'Stabbing'}}, 'InflictedDamageTypes': ['Stabbing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Striped Scorpion Chunk (2)'], 'Rare': ['Striped Scorpion Chunk (0-6)', 'Striped Scorpion Pincer (0-2)', 'Striped Scorpion Stinger (0-1)', 'Scorpion Venom (0-5)', 'Stabby Stinger (0-1)']},
        'Spawns': {'Environments': ['Gnarly Bark', 'Pergola Area'], 'MixRs': None},
    },
    'Toe Biter Leviathan': {
        'Stats': {'Description': 'This toe biter got big the old-fashioned way: eating and not dying. Drops toe biter shell, claw, and its own head on death.', 'Tier': 4, 'Health': 2890, 'Weaknesses': {'Spicy': 15}, 'Resistances': {'Fresh': 50, 'Water': 35, 'Slashing': 50}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': {'Venom': 50, 'Woozy': 90}, 'BuildupImmunities': ['Chill'], 'Weakpoints': ['Rump'], 'StunThreshold': 120, 'StunCooldown': '60 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Sweep': {'Damage': 140, 'DamageType': 'Smashing'}, '5-Hit Combos': {'Damage': 85, 'DamageType': ['Slashing', 'Stabbing']}, 'Charged Slam': {'Damage': 150, 'DamageType': 'Slashing'}, 'Ranged Clap': {'Damage': 100, 'DamageType': 'Smashing'}}, 'InflictedDamageTypes': ['Smashing', 'Slashing', 'Stabbing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Toe Biter Claw (1-2)', 'Toe Biter Head (0-1)', 'Toe Biter Shell (3-6)', 'Toe Biter Venom (1-3)'], 'Rare': ['Tickled Toenail (0-1)', 'Toe Biter Shell (0-4)', 'Toe Biter Venom (0-1)']},
        'Spawns': {'Environments': ['Rocky Chamber'], 'MixRs': None},
    },
    'Papa Toe Biter': {
        'Stats': {'Description': 'A devoted daddy toe biter who will aggressively protect his kids. Drops hatchable toe biter eggs on death.', 'Tier': 4, 'Health': 2890, 'Weaknesses': {'Spicy': 15}, 'Resistances': {'Fresh': 50, 'Water': 35, 'Slashing': 50}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': {'Venom': 50, 'Woozy': 90}, 'BuildupImmunities': ['Chill'], 'Weakpoints': ['Rump'], 'StunThreshold': 120, 'StunCooldown': '60 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Sweep': {'Damage': 125, 'DamageType': 'Smashing'}, '5-Hit Combo Slashes': {'Damage': 75, 'DamageType': 'Slashing'}, '5-Hit Combo Stabs': {'Damage': 85, 'DamageType': 'Stabbing'}, 'Charged Slam': {'Damage': 150, 'DamageType': 'Slashing'}, 'Ranged Clap': {'Damage': 100, 'DamageType': 'Smashing'}}, 'InflictedDamageTypes': ['Smashing', 'Slashing', 'Stabbing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Toe Biter Claw (1-2)', 'Toe Biter Egg (4)', 'Toe Biter Head (0-1)', 'Toe Biter Shell (3-6)', 'Toe Biter Venom (1-3)'], 'Rare': ['Tickled Toenail (0-1)', 'Toe Biter Shell (0-5)', 'Toe Biter Venom (0-1)']},
        'Spawns': {'Environments': ['Gnarly Bark'], 'MixRs': None},
    },
    'Termite Soldier': {
        'Stats': {'Description': 'Large, wood-chomping soldiers that will do anything to keep intruders out of the termite nest, up to and including exploding in sticky goop. Can drop termite part and termite chompers on death.', 'Tier': 4, 'Health': None, 'Weaknesses': {'Sour': 30, 'Spicy': 30, 'Stabbing': 15}, 'Resistances': {'Salty': 30, 'Slashing': 15}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': ['Woozy'], 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Angry', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': None, 'Rare': None},
        'Spawns': {'Environments': ['Skritch Fight', 'Fire Pit'], 'MixRs': None},
    },
    'Termite Worker': {
        'Stats': {'Description': 'Tough, wood-eating social insects that build hives in wood piles and allen logs. Drops termite part on death.', 'Tier': 4, 'Health': 800, 'Weaknesses': {'Sour': 30, 'Spicy': 30, 'Stabbing': 15}, 'Resistances': {'Salty': 30, 'Slashing': 15}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': ['Woozy'], 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Bite': {'Damage': 68, 'DamageType': 'Chopping'}, 'Lunge': {'Damage': 75, 'DamageType': 'Chopping'}, 'Dust Shot': {'Damage': 65, 'DamageType': 'Smashing'}}, 'InflictedDamageTypes': ['Smashing', 'Chopping'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Acid Gland (0-2)', 'Termite Part (1-3)'], 'Rare': ['Acid Gland (0-1)', 'Termite Part (0-3)']},
        'Spawns': {'Environments': ['Skritch Fight', 'Fire Pit'], 'MixRs': None},
    },
    'Termite King': {
        'Stats': {'Description': None, 'Tier': None, 'Health': None, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Angry', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': None, 'Rare': None},
        'Spawns': {'Environments': None, 'MixRs': None},
    },
    'Sunny': {
        'Stats': {'Description': 'Prince of Skunk Pond. Likes to bully the tadpoles. And by bully, I mean eat.', 'Tier': 5, 'Health': None, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Eat': {'Damage': 500, 'DamageType': 'Generic'}, 'Charge': {'Damage': 500, 'DamageType': 'Generic'}, 'Thrash': {'Damage': 500, 'DamageType': 'Generic'}}, 'InflictedDamageTypes': ['Generic'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Koi Fish Scale (10% Chance Per Hit)'], 'Rare': None},
        'Spawns': {'Environments': ['Skunk Pond'], 'MixRs': None},
    },
    'Calico': {
        'Stats': {'Description': 'Prince of Skunk Pond. Woke up on the wrong side of the bed. Fish bed. Do fish have beds?', 'Tier': 5, 'Health': None, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Eat': {'Damage': 500, 'DamageType': 'Generic'}, 'Charge': {'Damage': 500, 'DamageType': 'Generic'}, 'Thrash': {'Damage': 500, 'DamageType': 'Generic'}}, 'InflictedDamageTypes': ['Generic'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Koi Fish Scale (10% Chance Per Hit)'], 'Rare': None},
        'Spawns': {'Environments': ['Skunk Pond'], 'MixRs': None},
    },
    'Oriole': {
        'Stats': {'Description': "Prince of Skunk Pond. Seems mean at first but once you get to know him, he's actually even meaner.", 'Tier': 5, 'Health': None, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Eat': {'Damage': 500, 'DamageType': 'Generic'}, 'Charge': {'Damage': 500, 'DamageType': 'Generic'}, 'Thrash': {'Damage': 500, 'DamageType': 'Generic'}}, 'InflictedDamageTypes': ['Generic'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Koi Fish Scale (10% Chance Per Hit)'], 'Rare': None},
        'Spawns': {'Environments': ['Skunk Pond'], 'MixRs': None},
    },
    'Dagon': {
        'Stats': {'Description': 'Prince of The Abyss. The ancient pond jockeys worship and fear him in equal measure.', 'Tier': 5, 'Health': None, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Eat': {'Damage': 500, 'DamageType': 'Generic'}, 'Charge': {'Damage': 500, 'DamageType': 'Generic'}, 'Thrash': {'Damage': 500, 'DamageType': 'Generic'}}, 'InflictedDamageTypes': ['Generic'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Koi Fish Scale (10% Chance Per Hit)'], 'Rare': None},
        'Spawns': {'Environments': ['Monitoring Station'], 'MixRs': None},
    },
    'O.R.C. Red Soldier Ant': {
        'Stats': {'Description': 'A remote-controlled red soldier ant with special abilites. It can drop its O.R.C. Receiver on death as well as its creature parts.', 'Tier': 1, 'Health': 320, 'Weaknesses': {'Spicy': 25, 'Stabbing': 25}, 'Resistances': {'Slashing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': ['Eyes'], 'StunThreshold': 50, 'StunCooldown': '5 sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Bite': {'Damage': 37.5, 'DamageType': 'Chopping'}, '3-Combo Bite': {'Damage': 31.25, 'DamageType': 'Chopping'}, 'Charged Bite': {'Damage': 68.75, 'DamageType': 'Chopping'}, 'Stunning Bite': {'Damage': 37.5, 'DamageType': 'Chopping'}}, 'InflictedDamageTypes': ['Chopping'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Acid Gland (0-1)', 'O.R.C. Receiver (0-1)', 'Red Ant Head (0-1)', 'Red Ant Mandibles (0-2)', 'Red Ant Part (1-2)'], 'Rare': ['Acid Gland (0-1)', 'Red Ant Part (0-3)']},
        'Spawns': {'Environments': ['Network Center', 'Picnic O.R.C. Waves', 'Snackbar Front Area', 'Spider Den Anthill', 'Statue Area', 'Veggie Garden'], 'MixRs': ['Croquet Court MIX.R', 'Greenhouse MIX.R', 'Skunk Pond Area MIX.R']},
    },
    'O.R.C. Larva': {
        'Stats': {'Description': 'A hangry remoted-controlled larva with special abilites. It can drop an O.R.C. Receiver on death as well as regular creature parts.', 'Tier': 1, 'Health': 200, 'Weaknesses': {'Slashing': 25}, 'Resistances': {'Smashing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 25, 'StunCooldown': '5 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Bite': {'Damage': 43.75, 'DamageType': 'Chopping'}, 'ComboBite': {'Damage': 37.5, 'DamageType': 'Chopping'}, 'ChargedBite': {'Damage': 50, 'DamageType': 'Chopping'}}, 'InflictedDamageTypes': ['Chopping'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Acid Gland (0-1)', 'Larva Spike (1)', 'O.R.C. Receiver (0-1)'], 'Rare': ['Acid Gland (0-2)', 'Larva Spike (0-3)']},
        'Spawns': {'Environments': ['Network Center', 'Picnic O.R.C. Waves', 'Snackbar Front Area', 'Statue Area'], 'MixRs': ['Greenhouse MIX.R', 'Skunk Pond Area MIX.R']},
    },
    'O.R.C. Weaver Jr.': {
        'Stats': {'Description': 'A remoted-controlled orb weaver jr. with special abilites. Can drop an O.R.C. Receiver on death as well as regular creature parts.', 'Tier': 1, 'Health': 320, 'Weaknesses': {'Spicy': 25}, 'Resistances': {'Fresh': 25, 'Stabbing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Chill': 25, 'Venom': 50}, 'BuildupDamageResistance': {'Venom': 50}, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 50, 'StunCooldown': '5 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Bite': {'Damage': 43.75, 'DamageType': 'Stabbing'}, 'ThreeComboBite': {'Damage': 37.5, 'DamageType': 'Stabbing'}, 'ChargedBite': {'Damage': 62.5, 'DamageType': 'Stabbing'}}, 'InflictedDamageTypes': ['Stabbing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Orb Weaver Chunk (1-2)', 'O.R.C. Receiver (0-1)', 'Web Fiber (0-3)'], 'Rare': None},
        'Spawns': {'Environments': ['Ceremony Area', 'Garden O.R.C. Waves', 'Network Center', 'O.R.C. Stashes', 'Picnic O.R.C. Waves', 'Pine Hill', 'Statue Area'], 'MixRs': ['Croquet Court MIX.R']},
    },
    'O.R.C. Spiderling': {
        'Stats': {'Description': 'Belligerent in the best of times, these baby spiders are even worse when mind controlled. Drops web fiber on death.', 'Tier': 1, 'Health': 90, 'Weaknesses': {'Spicy': 26}, 'Resistances': {'Fresh': 25, 'Stabbing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Chill': 25, 'Venom': 50}, 'BuildupDamageResistance': {'Venom': 50}, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 20, 'StunCooldown': '5 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Bite': {'Damage': 25, 'DamageType': 'Stabbing'}}, 'InflictedDamageTypes': ['Stabbing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Web Fiber (1)'], 'Rare': ['O.R.C. Receiver (0-1)', 'Web Fiber (0-3)']},
        'Spawns': {'Environments': ['Garden O.R.C. Waves', 'Network Center', 'Picnic O.R.C. Waves', 'Statue Area'], 'MixRs': ['Croquet Court MIX.R', 'Skunk Pond Area MIX.R']},
    },
    'O.R.C. Ladybug': {
        'Stats': {'Description': "This giant's mind was twisted by O.R.C. technology. Can drop an O.R.C. Receiver on death as well as its creature parts.", 'Tier': 2, 'Health': 1000, 'Weaknesses': {'Fresh': 50, 'Smashing': 25}, 'Resistances': {'Spicy': 25, 'Stabbing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Sizzle': 25}, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': ['Legs'], 'StunThreshold': 75, 'StunCooldown': '5 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Bite': {'Damage': 94, 'DamageType': 'Chopping'}, 'RunningCharge': {'Damage': 150, 'DamageType': 'Chopping'}, 'SideHit': {'Damage': 125, 'DamageType': 'Smashing'}, 'BackBuck': {'Damage': 150, 'DamageType': 'Smashing'}}, 'InflictedDamageTypes': ['Chopping', 'Smashing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Ladybug Head (0-1)', 'Ladybug Part (1-5)', 'O.R.C. Receiver (0-1)'], 'Rare': ['Ladybug Head (0-1)', 'Ladybug Part (0-3)']},
        'Spawns': {'Environments': ['Picnic O.R.C. Waves', 'Picnic Table Area'], 'MixRs': ['Croquet Court MIX.R']},
    },
    'O.R.C. Bee': {
        'Stats': {'Description': 'A remote-controlled bee. May drop its O.R.C. Receiver on death as well as its creature parts.', 'Tier': 2, 'Health': 450, 'Weaknesses': {'Sour': 25, 'Slashing': 25}, 'Resistances': {'Smashing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': ['Eyes'], 'StunThreshold': 50, 'StunCooldown': '20 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Bite': {'Damage': 62.5, 'DamageType': 'Stabbing'}, 'ComboSting': {'Damage': 75, 'DamageType': 'Stabbing'}, 'ChargedSting': {'Damage': 100, 'DamageType': 'Stabbing'}, 'PollenCloud': {'Damage': 31.25, 'DamageType': 'Generic'}}, 'InflictedDamageTypes': ['Generic', 'Stabbing'], 'InflictedStatusEffects': ['- Movement Speed (Pollen Cloud)']},
        'Drops': {'Standard': ['Bee Fuzz (1-3)', 'Bee Stinger (0-1)', 'O.R.C. Receiver (0-1)'], 'Rare': ['Bee Fuzz (0-3)', 'Bee Stinger (0-1)', 'Pollen (0-1)']},
        'Spawns': {'Environments': ['Garden O.R.C. Waves', 'Ice Cream Cart Surroundings', 'Picnic O.R.C. Waves', 'Statue Area', 'Pergola Area', 'Pumpkin Patch'], 'MixRs': ['Skunk Pond Area MIX.R']},
    },
    'O.R.C. Mosquito': {
        'Stats': {'Description': 'A remoted-controlled mosquito, even has special abilites. It can drop an O.R.C. Receiver on death as well as its creature parts.', 'Tier': 2, 'Health': 500, 'Weaknesses': {'Fresh': 50, 'Slashing': 25}, 'Resistances': {'Smashing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 30, 'StunCooldown': '12 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Poke': {'Damage': 75, 'DamageType': 'Stabbing'}, 'ComboPoke': {'Damage': 56.25, 'DamageType': 'Stabbing'}, 'LoopDivebomb': {'Damage': 87.5, 'DamageType': 'Stabbing'}}, 'InflictedDamageTypes': ['Stabbing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Mosquito Beak (1)', 'Mosquito Blood Sack (When Filled)', 'O.R.C. Receiver (0-1)'], 'Rare': ['Mosquito Beak (0-2)', 'Mosquito Blood Sack (0-1)']},
        'Spawns': {'Environments': ['Ceremony Area', 'Fire Pit', 'Picnic O.R.C. Waves', 'Pumpkin Patch', 'Statue Area'], 'MixRs': None},
    },
    'O.R.C. Stinkbug': {
        'Stats': {'Description': 'Remoted-controlled stinkbug which reel foes into their deadly fumes. Drop O.R.C. Receiver as well as its creature parts.', 'Tier': 2, 'Health': {'Normal': 800, 'General Diesel': 1100}, 'Weaknesses': {'Fresh': 25, 'Stabbing': 25}, 'Resistances': {'Smashing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': ['Woozy'], 'Weakpoints': None, 'StunThreshold': 75, 'StunCooldown': '5 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Bite': {'Damage': {'Normal': 62.5, 'GeneralDiesel': 75}, 'DamageType': 'Chopping'}, 'GasLeap': {'Damage': {'Normal': 81.25, 'GeneralDiesel': 93.75}, 'DamageType': 'Smashing'}}, 'InflictedDamageTypes': ['Chopping', 'Smashing'], 'InflictedStatusEffects': ['Gas Hazard']},
        'Drops': {'Standard': ['O.R.C. Receiver (0-1)', 'Stinkbug Gas Sack (0-2)', 'Stinkbug Part (1-6)'], 'Rare': ['Stinkbug Gas Sack (0-2)', 'Stinkbug Part (0-4)']},
        'Spawns': {'Environments': ['Entrance Area', 'Fire Pit', 'Statue Area'], 'MixRs': None},
    },
    'O.R.C. Weaver': {
        'Stats': {'Description': 'A remoted-controlled orb weaver spider. Its roar boosts the speed of allies. Can drop an O.R.C. Receiver on death, and creature parts.', 'Tier': 2, 'Health': 700, 'Weaknesses': {'Spicy': 25}, 'Resistances': {'Fresh': 25, 'Stabbing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Chill': 25, 'Venom': 50}, 'BuildupDamageResistance': {'Venom': 50}, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 75, 'StunCooldown': '5 sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Bite': {'Damage': 62.5, 'DamageType': 'Stabbing'}, '3-Combo Bite': {'Damage': 37.5, 'DamageType': 'Stabbing'}, 'Charged Bite': {'Damage': 81.25, 'DamageType': 'Stabbing'}}, 'InflictedDamageTypes': ['Stabbing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Orb Weaver Chunk (2-5)', 'Orb Weaver Fang (0-1)', 'O.R.C. Receiver (0-1)', 'Web Fiber (0-4)'], 'Rare': ['Orb Weaver Chunk (0-2)', 'Web Fiber (0-1)']},
        'Spawns': {'Environments': ['Ceremony Area', 'Gnarly Bark', 'Hatchery Anthill', 'Milk Molar Stash', 'Picnic O.R.C. Waves', 'Pine Hill', 'Statue Area'], 'MixRs': ['Croquet Court MIX.R', 'Greenhouse MIX.R', 'Skunk Pond Area MIX.R']},
    },
    'O.R.C. Bombardier Beetle': {
        'Stats': {'Description': 'This remote-controlled beetle with special abilities can drop an O.R.C. Receiver on death as well as its creature parts.', 'Tier': 2, 'Health': 900, 'Weaknesses': {'Fresh': 50, 'Slashing': 25}, 'Resistances': {'Spicy': 50, 'Smashing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': ['Sizzle'], 'Weakpoints': ['Rump'], 'StunThreshold': 75, 'StunCooldown': '10 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Bite': {'Damage': 81.25, 'DamageType': 'Smashing'}, 'CloseRangeSpray': {'Damage': 75, 'DamageType': 'Sizzle'}, 'RangedShot': {'Damage': 87.5, 'DamageType': 'Sizzle'}, 'ThreeUpwardsShot': {'Damage': 87.5, 'DamageType': 'Sizzle'}}, 'InflictedDamageTypes': ['Smashing', 'Sizzle'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': None, 'Rare': None},
        'Spawns': {'Environments': ['Fire Pit', 'Picnic O.R.C. Waves', 'Pine Hill', 'Statue Area'], 'MixRs': None},
    },
    'O.R.C. Weevil': {
        'Stats': {'Description': 'An evil weevil rigged to blow on contact. Can drop unstable goo and a weevil nose on death.', 'Tier': 2, 'Health': 45, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 'N/A', 'StunCooldown': 'N/A'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Explosion': {'Damage': 50, 'DamageType': 'Explosion'}}, 'InflictedDamageTypes': ['Explosion'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Unstable Goo (1)', 'Weevil Nose (0-1)'], 'Rare': ['O.R.C. Receiver (0-1)', 'Unstable Goo (0-1)']},
        'Spawns': {'Environments': ['Bridge', 'Ceremony Area', 'Croquet Court', 'Garden O.R.C. Waves', 'Network Center', 'Picnic O.R.C. Waves', 'Picnic Table Area', 'Pine Hill'], 'MixRs': ['Croquet Court MIX.R', 'Greenhouse MIX.R', 'Skunk Pond Area MIX.R']},
    },
    'O.R.C. Northern Scorpling': {
        'Stats': {'Description': 'A remote-controlled northern scorpling with special abilites. It can drop an O.R.C. Receiver on death as well as its creature parts.', 'Tier': 2, 'Health': 200, 'Weaknesses': {'Smashing': 25}, 'Resistances': {'Fresh': 50, 'Slashing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Venom': 50}, 'BuildupDamageResistance': {'Venom': 50}, 'BuildupImmunities': ['Chill'], 'Weakpoints': None, 'StunThreshold': 20, 'StunCooldown': '5 sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Claw Slash': {'Damage': 37.5, 'DamageType': 'Stabbing'}}, 'InflictedDamageTypes': ['Stabbing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Northern Scorpion Chunk (1-2)'], 'Rare': ['Northern Scorpion Chunk (0-1)', 'O.R.C. Receiver (0-1)']},
        'Spawns': {'Environments': ['Garden O.R.C. Waves', 'Ice Cream Cart Surroundings', 'Picnic O.R.C. Waves', 'O.R.C. Stashes', 'Statue Area'], 'MixRs': ['Croquet Court MIX.R', 'Greenhouse MIX.R']},
    },
    'O.R.C. Northern Scorpion': {
        'Stats': {'Description': 'An aggressive northern Scorpion with special abilites. It can drop an O.R.C. Receiver on death as well as its creature parts.', 'Tier': 2, 'Health': {'Normal': 875, 'Captains': 1175}, 'Weaknesses': {'Smashing': 25}, 'Resistances': {'Fresh': 50, 'Slashing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Venom': 50}, 'BuildupDamageResistance': {'Venom': 50}, 'BuildupImmunities': ['Chill'], 'Weakpoints': ['Rump', 'Stinger'], 'StunThreshold': 75, 'StunCooldown': '5 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Claw Slash': {'Damage': 88, 'DamageType': 'Stabbing'}, '2-Hit Combo': {'Damage': 35, 'DamageType': 'Stabbing'}, '4-Hit Combo': {'Damage': 44, 'DamageType': 'Stabbing'}, 'Claw Slam': {'Damage': 90, 'DamageType': 'Stabbing'}, 'Burrow Strike': {'Damage': 113, 'DamageType': 'Stabbing'}}, 'InflictedDamageTypes': ['Stabbing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Northern Scorpion Chunk (2-5)', 'Northern Scorpion Pincer (0-1)', 'Northern Scorpion Stinger (0-1)', 'O.R.C. Receiver (0-1)', 'Scorpion Venom (0-3)'], 'Rare': ['Northern Scorpion Chunk (0-3)', 'Northern Scorpion Pincer (0-1)', 'Scorpion Venom (0-1)', 'Stabby Stinger (0-1)']},
        'Spawns': {'Environments': ['Garden O.R.C. Waves', 'Statue Area'], 'MixRs': ['Croquet Court MIX.R']},
    },
    'O.R.C. Northern Scorpion Jr.': {
        'Stats': {'Description': 'A young remote-controlled northern scorpion. May drop its O.R.C. Receiver as well as creature parts.', 'Tier': 2, 'Health': 600, 'Weaknesses': {'Smashing': 25}, 'Resistances': {'Slashing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Venom': 50}, 'BuildupDamageResistance': {'Venom': 50}, 'BuildupImmunities': ['Chill'], 'Weakpoints': ['Rump', 'Stinger'], 'StunThreshold': 50, 'StunCooldown': '5 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Claw Slash': {'Damage': 50, 'DamageType': 'Chopping'}, '2-Hit Combo': {'Damage': 35, 'DamageType': 'Chopping'}, '4-Hit Combo': {'Damage': 43.75, 'DamageType': 'Chopping'}, 'Charged Hit': {'Damage': 68.75, 'DamageType': 'Chopping'}, 'Burrow Strike': {'Damage': 75, 'DamageType': 'Stabbing'}, 'Laser Turret': {'Damage': 140, 'DamageType': 'Laser'}}, 'InflictedDamageTypes': ['Stabbing', 'Laser'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Northern Scorpion Chunk (1-2)', 'Scorpion Venom (0-1)'], 'Rare': ['Northern Scorpion Chunk (0-3)', 'O.R.C. Receiver (0-1)']},
        'Spawns': {'Environments': ['Ice Cream Cart Surroundings', 'O.R.C. Stashes', 'Picnic O.R.C. Waves', 'Statue Area'], 'MixRs': ['Croquet Court MIX.R']},
    },
    'O.R.C. Blue Butterfly': {
        'Stats': {'Description': 'A remote-controlled blue butterfly uses chill to help allies. May drop its O.R.C. Receiver on death as well as creature parts.', 'Tier': 2, 'Health': {'Normal': 425, 'Captains': 825}, 'Weaknesses': {'Spicy': 25, 'Slashing': 25}, 'Resistances': {'Fresh': 50, 'Smashing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Chill': 75}, 'BuildupDamageResistance': None, 'BuildupImmunities': ['Dust'], 'Weakpoints': None, 'StunThreshold': 30, 'StunCooldown': '12 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Divebomb Headbutt': {'Damage': 31, 'DamageType': 'Smashing'}, '3-Combo Bite': {'Damage': 25, 'DamageType': 'Smashing'}, 'Chilling Gust': {'Damage': 44, 'DamageType': 'Smashing'}}, 'InflictedDamageTypes': ['Smashing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Blue Butterfly Chunk (1-5)', 'Blue Butterfly Scales (0-2)', 'Blue Butterfly Wing (0-1)', 'O.R.C. Receiver (0-1)'], 'Rare': ['Blue Butterfly Chunk (0-3)', 'Blue Butterfly Scales (0-1)', 'Shivering Scale (0-1)']},
        'Spawns': {'Environments': ['Fire Pit', 'Ceremony Area', 'Garden O.R.C. Waves', 'Gnarly Bark', 'Gum Stash', 'Picnic O.R.C. Waves', 'Pine Hill', 'Pumpkin Patch'], 'MixRs': ['Skunk Pond Area MIX.R']},
    },
    'O.R.C. Cockroach Nymph': {
        'Stats': {'Description': 'A remoted-controlled cockroach nymph. It can drop an O.R.C. Receiver, and other parts.', 'Tier': 2, 'Health': 400, 'Weaknesses': None, 'Resistances': {'Fresh': 25, 'Spicy': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Chill': 50, 'Sizzle': 50, 'Venom': 50}, 'BuildupDamageResistance': {'Venom': 25}, 'BuildupImmunities': ['Woozy'], 'Weakpoints': None, 'StunThreshold': 70, 'StunCooldown': '5 sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Bite': {'Damage': 15, 'DamageType': 'Stabbing'}}, 'InflictedDamageTypes': ['Stabbing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['O.R.C. Receiver (0-1)', 'Roach Chunk (1-3)'], 'Rare': ['Roach Chunk (0-3)']},
        'Spawns': {'Environments': ['Candy Stash', 'Garden O.R.C. Waves', 'Fire Pit', 'Network Center'], 'MixRs': ['Greenhouse MIX.R']},
    },
    'O.R.C. Cockroach': {
        'Stats': {'Description': 'A remote-controlled cockroach with special abilites. Can drop an O.R.C. Receiver on death as well as regular creature parts.', 'Tier': 2, 'Health': 1000, 'Weaknesses': None, 'Resistances': {'Fresh': 25, 'Spicy': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Chill': 50, 'Sizzle': 50, 'Venom': 50}, 'BuildupDamageResistance': {'Venom': 25}, 'BuildupImmunities': ['Woozy'], 'Weakpoints': None, 'StunThreshold': 70, 'StunCooldown': '5 sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Bite': {'Damage': 30, 'DamageType': 'Stabbing'}, '3-Hit Combo Bite': {'Damage': 25, 'DamageType': 'Stabbing'}, 'Side Kick': {'Damage': 25, 'DamageType': 'Stabbing'}, 'Headless Ram': {'Damage': 25, 'DamageType': 'Stabbing'}}, 'InflictedDamageTypes': ['Stabbing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['O.R.C. Receiver (0-1)', 'Roach Chunk (2-4)', 'Roach Head (0-1)'], 'Rare': ['Apple Bits (0-1)', 'Billy Hog Bite (0-1)', 'Cookie Sandwich Bits (0-1)', 'Roach Chunk (0-4)', 'Rotten Food (0-1)', 'Spoiled Meat (0-1)']},
        'Spawns': {'Environments': ['Fire Pit', 'Network Center'], 'MixRs': None},
    },
    'O.R.C. Cockroach Queen': {
        'Stats': {'Description': 'A remote-controlled cockroach queen has scary new abilites. It can drop an O.R.C. Receiver on death as well as its creature parts.', 'Tier': 2, 'Health': {'Normal': 1650, 'General Berserker': 1950}, 'Weaknesses': None, 'Resistances': {'Fresh': 50, 'Spicy': 50}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Chill': 50, 'Venom': 75}, 'BuildupDamageResistance': {'Venom': 50}, 'BuildupImmunities': ['Sizzle', 'Woozy', 'Gas Hazard'], 'Weakpoints': None, 'StunThreshold': 90, 'StunCooldown': '20 sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Bite': {'Damage': 50, 'DamageType': 'Stabbing'}, '3-Hit Combo Bite': {'Damage': 50, 'DamageType': 'Stabbing'}, 'Side Kick': {'Damage': 45, 'DamageType': 'Stabbing'}, 'Body Slam': {'Damage': 60, 'DamageType': 'Smashing'}, 'Acid Spray': {'Damage': 50, 'DamageType': 'Sizzling'}, 'Headless Ram': {'Damage': 45, 'DamageType': 'Stabbing'}, 'Headless Spray': {'Damage': 30, 'DamageType': 'Sizzling'}}, 'InflictedDamageTypes': ['Sizzling', 'Smashing', 'Stabbing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Everlasting Hogstopper (0-1)', 'O.R.C. Receiver (2)', 'Roach Chunk (4-9)', 'Roach Head (1)', 'Roach Milk (2-4)', 'Roach Rage (General Berserker)', 'Rotten Food (0-1)', 'Spoiled Meat (0-1)'], 'Rare': ['Apple Bits (0-1)', 'Billy Hog Bite (0-1)', 'Cookie Sandwich Bits (0-1)', 'Fresh Apple Bits (0-1)', 'Fresh Billy Hog Bite (0-1)', 'Fresh Cookie Sandwich Bits (0-1)', 'Roach Chunk (0-3)', 'Roach Milk (0-1)']},
        'Spawns': {'Environments': ['Garden O.R.C. Waves', 'Network Center'], 'MixRs': None},
    },
    'O.R.C. Wolf Spider': {
        'Stats': {'Description': 'A remote-controlled wolf spider. Can drop an O.R.C. Receiver on death as well as creature parts.', 'Tier': 3, 'Health': {'Normal': 1500, 'Bandit': 1300}, 'Weaknesses': {'Spicy': 25}, 'Resistances': {'Smashing': 25, 'Stabbing': 25, 'Fresh': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Chill': 50, 'Venom': 75}, 'BuildupDamageResistance': {'Venom': 90}, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 90, 'StunCooldown': '20 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Bite': {'Damage': 94, 'DamageType': 'Smashing'}, '5-Combo Bite': {'Damage': 125, 'DamageType': 'Smashing'}, 'Charged Lunge': {'Damage': 125, 'DamageType': 'Smashing'}, 'Jump Attack': {'Damage': 119, 'DamageType': 'Smashing'}, 'Counter Attack': {'Damage': 106, 'DamageType': 'Smashing'}}, 'InflictedDamageTypes': ['Smashing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['O.R.C. Receiver (0-1)', 'Spider Venom (0-4)', 'Wolf Spider Chunk (3-6)', 'Wolf Spider Fang (0-2)'], 'Rare': ['Wolf Spider Chunk (0-1)']},
        'Spawns': {'Environments': ['Boom Stick Stash', 'Network Center'], 'MixRs': ['Greenhouse MIX.R']},
    },
    'O.R.C. Praying Mantis Nymph': {
        'Stats': {'Description': 'An enthralled apex predator--it hungers for teens. Can drop a O.R.C. Receiver and its creature parts if defeated.', 'Tier': 3, 'Health': {'Normal': 1400, 'Lieutenant Blade': 1500}, 'Weaknesses': {'Fresh': 25, 'Slashing': 25}, 'Resistances': {'Spicy': 50, 'Smashing': 25, 'Stabbing': 50}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Chill': 25, 'Sizzle': 50}, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': ['Eyes'], 'StunThreshold': 90, 'StunCooldown': '20 sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Slash': {'Damage': 94, 'DamageType': ['Chopping', 'Slashing']}, '3-Hit Combo Slash': {'Damage': 94, 'DamageType': ['Chopping', 'Slashing']}, 'Charged Strike': {'Damage': 125, 'DamageType': ['Chopping', 'Slashing']}, 'Pounce': {'Damage': 113, 'DamageType': ['Chopping', 'Slashing']}, 'Vertical Shockwave': {'Damage': 106, 'DamageType': ['Chopping', 'Slashing']}}, 'InflictedDamageTypes': ['Chopping', 'Slashing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['O.R.C. Receiver (0-1)', 'Praying Mantis Chunk (2-6)', 'Praying Mantis Claw (0-2)', 'Praying Mantis Head (0-1)'], 'Rare': ['Cleaving Claw (0-1)', 'Praying Mantis Chunk (0-6)']},
        'Spawns': {'Environments': ['Statue Area', 'Pumpkin Patch'], 'MixRs': ['Croquet Court MIX.R']},
    },
    'O.R.C. Cricket': {
        'Stats': {'Description': 'This remote-controlled cricket bolsters allies with a militant tune. Can drop an O.R.C. Receiver on death as well as its creature parts.', 'Tier': 3, 'Health': {'Normal': 1400, 'Private Bouncer': 1800}, 'Weaknesses': {'Fresh': 50, 'Smashing': 25}, 'Resistances': {'Spicy': 25, 'Stabbing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 75, 'StunCooldown': '5 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'3-Hit Combo Bite': {'Damage': 110, 'DamageType': 'Stabbing'}, 'Charged Headbutt': {'Damage': 140, 'DamageType': 'Stabbing'}, 'Back Kick': {'Damage': 119, 'DamageType': 'Stabbing'}, 'Leap of Faith': {'Damage': 150, 'DamageType': 'Stabbing'}}, 'InflictedDamageTypes': ['Stabbing'], 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Cricket Drumstick (0-2)', 'Cricket Head (0-1)', 'Cricket Part (1-5)', 'O.R.C. Receiver (0-1)'], 'Rare': ['Fabulous Femur (0-1)', 'Cricket Part (0-4)']},
        'Spawns': {'Environments': ['Garden O.R.C. Waves', 'Greenhouse'], 'MixRs': None},
    },
    'O.R.C. Wasp': {
        'Stats': {'Description': 'A remote-controlled wasp with aggression jacked to eleven. Can drop an O.R.C. Receiver on death as well as its creature parts.', 'Tier': 3, 'Health': {'Normal': 1075, 'Sergeant Stinger': 1375}, 'Weaknesses': {'Salty': 50}, 'Resistances': {'Slashing': 25, 'Explosive': 50, 'Stabbing': 50}, 'BuildupWeaknesses': None, 'BuildupResistances': ['Gas Hazard'], 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 100, 'StunCooldown': '20 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Sting': {'Damage': 50, 'DamageType': 'Stabbing'}, 'Charged Sting': {'Damage': 87.5, 'DamageType': 'Stabbing'}, 'Stinger Shot': {'Damage': 62.5, 'DamageType': 'Smashing'}}, 'InflictedDamageTypes': ['Stabbing', 'Smashing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['O.R.C. Receiver (0-1)', 'Pollen (0-4)', 'Wasp Leg (0-2)', 'Wasp Shell (1-5)'], 'Rare': ['Pollen (0-1)', 'Wasp Leg (0-2)', 'Wasp Shell (0-1)']},
        'Spawns': {'Environments': ['Garden O.R.C. Waves', 'Gnarly Bark', 'Pumpkin Patch'], 'MixRs': ['Greenhouse MIX.R']},
    },
    'O.R.C. Wasp Drone': {
        'Stats': {'Description': 'A wasp drone that provides healing backup to nearby O.R.C.s. Can drop an O.R.C. Receiver on death as well as its creature parts.', 'Tier': 3, 'Health': 1075, 'Weaknesses': {'Salty': 50}, 'Resistances': {'Damage': 25, 'Slashing': 25, 'Explosive': 50, 'Stabbing': 50}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 100, 'StunCooldown': '20 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Sting': {'Damage': 50, 'DamageType': 'Stabbing'}, 'Stinger Shot': {'Damage': 62.5, 'DamageType': 'Smashing'}}, 'InflictedDamageTypes': ['Stabbing', 'Smashing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['O.R.C. Receiver (0-1)', 'Pollen (0-4)', 'Wasp Leg (0-2)', 'Wasp Shell (1-5)'], 'Rare': ['Pollen (0-1)', 'Wasp Leg (0-2)', 'Wasp Shell (0-1)']},
        'Spawns': {'Environments': ['Garden O.R.C. Waves'], 'MixRs': ['Greenhouse MIX.R']},
    },
    'O.R.C. Pincher Earwig': {
        'Stats': {'Description': 'This remote-controlled earwig pincher will pinch with enhanced ferocity. Can drop an O.R.C. Receiver on death as well as its creature parts.', 'Tier': 3, 'Health': {'Normal': 1000, 'Colonel Creeper': 1500}, 'Weaknesses': {'Sour': 25}, 'Resistances': {'Spicy': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 75, 'StunCooldown': '4 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'3-Hit Combo': {'Damage': 68.75, 'DamageType': 'Chopping'}, '5-Hit Combo': {'Damage': 68.75, 'DamageType': 'Chopping'}, 'Charged Pinch': {'Damage': 112.5, 'DamageType': 'Chopping'}}, 'InflictedDamageTypes': ['Chopping'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Earwig Head (0-1)', 'Earwig Part (2-4)', 'Earwig Pincer (0-2)', 'O.R.C. Receiver (0-1)'], 'Rare': ['Earwig Part (0-4)', 'Earwig Pincer (0-1)', 'Pincer Pincher (0-1)']},
        'Spawns': {'Environments': ['O.R.C. Stashes', 'Garden O.R.C. Waves', 'Greenhouse', 'Greenhouse Surroundings'], 'MixRs': ['Greenhouse MIX.R']},
    },
    'O.R.C. Whipper Earwig': {
        'Stats': {'Description': 'A remote-controlled earwig whipper. Can drop an O.R.C. Receiver on death as well as its creature parts.', 'Tier': 3, 'Health': 1300, 'Weaknesses': {'Sour': 25}, 'Resistances': {'Spicy': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 75, 'StunCooldown': '4 sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'3-Hit Combo': {'Damage': 68.75, 'DamageType': 'Chopping'}, '5-Hit Combo': {'Damage': 68.75, 'DamageType': 'Chopping'}, 'Charged Pinch': {'Damage': 112.5, 'DamageType': 'Chopping'}, 'Tail Whip': {'Damage': 68.75, 'DamageType': 'Chopping'}, 'Rock Throw': {'Damage': 87.5, 'DamageType': 'Smashing'}}, 'InflictedDamageTypes': ['Chopping', 'Smashing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Earwig Head (0-1)', 'Earwig Part (2-4)', 'Earwig Pincer (0-2)', 'O.R.C. Receiver (0-1)'], 'Rare': ['Earwig Part (0-4)', 'Earwig Pincer (0-1)', 'Pincer Pincher (0-1)']},
        'Spawns': {'Environments': ['Garden O.R.C. Waves', 'Greenhouse', 'Greenhouse Surroundings'], 'MixRs': ['Greenhouse MIX.R']},
    },
    'O.R.C. Potato Beetle': {
        'Stats': {'Description': 'This remote-controlled potato beetle heals allies when it roars. Can drop an O.R.C. Receiver on death as well as its creature parts.', 'Tier': 3, 'Health': {'Normal': 1500, 'Chief Titan': 1900}, 'Weaknesses': {'Fresh': 50, 'Smashing': 25}, 'Resistances': {'Spicy': 25, 'Stabbing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': ['Legs'], 'StunThreshold': 75, 'StunCooldown': '5 sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Bite': {'Damage': 106.25, 'DamageType': 'Chopping'}, 'Running Charge': {'Damage': 162.5, 'DamageType': 'Chopping'}, 'Side Hit': {'Damage': 137.5, 'DamageType': 'Smashing'}, 'Back Buck': {'Damage': 162.5, 'DamageType': 'Smashing'}, 'Laser Turret': {'Damage': 140, 'DamageType': 'Laser'}}, 'InflictedDamageTypes': ['Chopping', 'Smashing', 'Laser'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['O.R.C. Receiver (0-1)', 'Potato Beetle Head (0-1)', 'Potato Beetle Shell (1-5)'], 'Rare': ['Potato Beetle Head (0-1)', 'Potato Beetle Shell (0-3)']},
        'Spawns': {'Environments': ['Garden O.R.C. Waves', 'Gum Stash', 'Greenhouse Surroundings', 'Pumpkin Patch', 'Sinkhole Anthill', 'Veggie Garden'], 'MixRs': ['Greenhouse MIX.R']},
    },
    'O.R.C. Rust Beetle': {
        'Stats': {'Description': 'A corrosive rust beetle compelled to devastate. Can drop an O.R.C. Receiver on death as well as its creature parts.', 'Tier': 3, 'Health': {'Normal': 938, 'The Red Baron': 1338}, 'Weaknesses': {'Water': 100, 'Slashing': 25}, 'Resistances': {'Sour': 75, 'Stabbing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Sizzle': 50}, 'BuildupDamageResistance': None, 'BuildupImmunities': ['Tang'], 'Weakpoints': ['Rump'], 'StunThreshold': 75, 'StunCooldown': '5 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Bite': {'Damage': 50, 'DamageType': 'Stabbing'}, 'Close-Range Spray': {'Damage': 38, 'DamageType': 'Sour'}, 'Ranged Shot': {'Damage': 56, 'DamageType': 'Sour'}, '3 Upwards Shot': {'Damage': 56, 'DamageType': 'Sour'}}, 'InflictedDamageTypes': ['Sour', 'Stabbing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Boiling Gland (0-1)', 'O.R.C. Receiver (0-1)', 'Rust Beetle Parts (1-3)'], 'Rare': ['Boiling Gland (0-1)', 'Rust Beetle Parts (0-6)']},
        'Spawns': {'Environments': ['Garden O.R.C. Waves', 'Greenhouse Surroundings', 'Veggie Garden'], 'MixRs': ['Greenhouse MIX.R', 'Skunk Pond Area MIX.R']},
    },
    'O.R.C. Firefly': {
        'Stats': {'Description': 'A remote-controlled firefly. Can drop an O.R.C. Receiver on death as well as its creature parts.', 'Tier': 3, 'Health': 495, 'Weaknesses': {'Smashing': 50}, 'Resistances': {'Spicy': 50, 'Stabbing': 50, 'Damage': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 30, 'StunCooldown': '20 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Ranged Shot': {'Damage': 75, 'DamageType': 'Smashing'}}, 'InflictedDamageTypes': ['Smashing'], 'InflictedStatusEffects': ['- Movement Speed']},
        'Drops': {'Standard': ['Firefly Shell (0-2)', 'Glow Goo (1-3)', 'O.R.C. Receiver (0-1)'], 'Rare': ['Firefly Shell (0-3)', 'Glow Goo (0-8)']},
        'Spawns': {'Environments': ['Bridge', 'Garden O.R.C. Waves', 'Skunk Pond', 'Veggie Garden'], 'MixRs': ['Greenhouse MIX.R', 'Skunk Pond Area MIX.R']},
    },
    'O.R.C. Black Soldier Ant': {
        'Stats': {'Description': 'A remote-controlled black soldier ant with special abilities. It can drop an O.R.C. Receiver on death ase well as its creature parts.', 'Tier': 3, 'Health': {'Normal': 680, 'Named': 1350}, 'Weaknesses': {'Spicy': 25, 'Stabbing': 25}, 'Resistances': {'Sour': 50, 'Slashing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Tang': 75}, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': ['Eyes'], 'StunThreshold': 50, 'StunCooldown': '5 sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'3-Combo Bite': {'Damage': 69, 'DamageType': 'Chopping'}, 'Charged Bite': {'Damage': 106, 'DamageType': 'Chopping'}, 'Stunning Bite': {'Damage': 75, 'DamageType': 'Chopping'}, 'Tang Spit': {'Damage': 100, 'DamageType': 'Sour'}}, 'InflictedDamageTypes': ['Chopping', 'Sour'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': [' O.R.C. Receiver (0-1)', 'Black Ant Head (0-1)', 'Black Ant Mandibles (1-2)', 'Black Ant Part (0-2)'], 'Rare': ['Black Ant Head (0-1)', 'Black Ant Mandibles (0-1)', 'Black Ant Part (0-3)']},
        'Spawns': {'Environments': ['Garden O.R.C. Waves', 'Gum Stash', 'Pumpkin Patch', 'Sinkhole Anthill'], 'MixRs': ['Greenhouse MIX.R', 'Skunk Pond Area MIX.R']},
    },
    'O.R.C. Broodmother': {
        'Stats': {'Description': 'The terrifying queen of spiders known as the Broodmother is now under the control of the Masked Stranger. Drops broodmother chunks on death.', 'Tier': 3, 'Health': 2500, 'Weaknesses': None, 'Resistances': {'Damage Phases': {'Phase 1': 50, 'Phase 2': 70}, 'Sour': 50, 'Water': 35}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Chill': 50, 'Woozy': 50}, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 350, 'StunCooldown': '120 sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Bite': {'Damage': 88, 'DamageType': 'Stabbing'}, '3-Combo Bite': {'Damage': 77, 'DamageType': 'Stabbing'}, '5-Combo Bite': {'Damage': 71.5, 'DamageType': 'Stabbing'}, 'Charged Bite': {'Damage': 110, 'DamageType': ['Smashing', 'Stabbing']}, 'Jump Attack': {'Damage': 99, 'DamageType': 'Stabbing'}, 'Side Lunge': {'Damage': 99, 'DamageType': 'Smashing'}, 'Sour Projectiles': {'Damage': 20, 'DamageType': 'Sour'}}, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Broodmother Chunk (6)'], 'Rare': None},
        'Spawns': {'Environments': ['Ominent Field Archives'], 'MixRs': None},
    },
    'O.R.C. Green Shield Bug': {
        'Stats': {'Description': 'An especially rank green shield bug. It can drop an O.R.C. Reviever on deather as well as its creature parts', 'Tier': 3, 'Health': None, 'Weaknesses': {'Stabbing': 15, 'Fresh': 15}, 'Resistances': {'Smashing': 25, 'Gas Hazard': 90, 'Spicy': 75}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 120, 'StunCooldown': '60 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': None, 'Rare': None},
        'Spawns': {'Environments': ['Bridge'], 'MixRs': None},
    },
    'O.R.C. Toe Biter Nymph': {
        'Stats': {'Description': 'A remote-controlled toe biter nymph. It can drop an O.R.C. Receiver on death as well as its creature parts.', 'Tier': 3, 'Health': None, 'Weaknesses': {'Spicy': 15}, 'Resistances': {'Fresh': 50, 'Water': 35, 'Slashing': 50}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': {'Venom': 50, 'Woozy': 90}, 'BuildupImmunities': ['Chill'], 'Weakpoints': ['Rump'], 'StunThreshold': 75, 'StunCooldown': '10 sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': None, 'Rare': None},
        'Spawns': {'Environments': ['Rime Rend Stash'], 'MixRs': ['Skunk Pond Area MIX.R']},
    },
    'O.R.C. Toe Biter': {
        'Stats': {'Description': 'An extra aggressive toe biter. It can drop an O.R.C. Receiver on death as well as its creature parts.', 'Tier': 3, 'Health': None, 'Weaknesses': {'Spicy': 15}, 'Resistances': {'Fresh': 50, 'Water': 35, 'Slashing': 50}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': {'Venom': 50, 'Woozy': 90}, 'BuildupImmunities': ['Chill'], 'Weakpoints': ['Rump'], 'StunThreshold': 75, 'StunCooldown': '10 sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': None, 'Rare': None},
        'Spawns': {'Environments': ['Rime Rend Stash'], 'MixRs': ['Skunk Pond Area MIX.R']},
    },
    'O.R.C. Striped Bark Scorpling': {
        'Stats': {'Description': 'A remote-controlled striped bark scorpling. It can drop an O.R.C. Receiver on death as well as its creature parts.', 'Tier': 3, 'Health': None, 'Weaknesses': {'Smashing': 15}, 'Resistances': {'Fresh': 50, 'Slashing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Venom': 50}, 'BuildupDamageResistance': {'Venom': 50}, 'BuildupImmunities': ['Chill'], 'Weakpoints': None, 'StunThreshold': 30, 'StunCooldown': '5 sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': None, 'Rare': None},
        'Spawns': {'Environments': None, 'MixRs': ['Skunk Pond Area MIX.R']},
    },
    'O.R.C. Striped Bark Scorpion Jr.': {
        'Stats': {'Description': 'A young remote-controlled striped bark scorpion. May drop its O.R.C. Receiver as well as its creature parts.', 'Tier': 3, 'Health': None, 'Weaknesses': {'Smashing': 15}, 'Resistances': {'Fresh': 50, 'Slashing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Venom': 50}, 'BuildupDamageResistance': {'Venom': 50}, 'BuildupImmunities': ['Chill'], 'Weakpoints': ['Rump', 'Stinger'], 'StunThreshold': 60, 'StunCooldown': '5 sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': None, 'Rare': None},
        'Spawns': {'Environments': ['Gnarly Bark'], 'MixRs': ['Skunk Pond Area MIX.R']},
    },
    'O.R.C. Tiger Mosquito': {
        'Stats': {'Description': 'A ravenous tiger mosquito out for blood. It can drop an O.R.C. Receiver on death as well as its creature parts.', 'Tier': 3, 'Health': None, 'Weaknesses': {'Fresh': 50, 'Slashing': 25}, 'Resistances': {'Smashing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 30, 'StunCooldown': '12 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': None, 'Rare': None},
        'Spawns': {'Environments': ['Pergola Area'], 'MixRs': None},
    },
    'O.R.C. Toe Biter Leviathan': {
        'Stats': {'Description': 'A very hostile toe biter leviathan. It can drop an O.R.C. Receiver on death as well as its creature parts.', 'Tier': 4, 'Health': None, 'Weaknesses': {'Spicy': 15}, 'Resistances': {'Fresh': 50, 'Water': 35, 'Slashing': 50}, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': {'Venom': 50, 'Woozy': 90}, 'BuildupImmunities': ['Chill'], 'Weakpoints': ['Rump'], 'StunThreshold': 75, 'StunCooldown': '10 sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': None, 'Rare': None},
        'Spawns': {'Environments': ['Koi Fish Scale Stash'], 'MixRs': ['Skunk Pond Area MIX.R']},
    },
    'O.R.C. Striped Bark Scorpion': {
        'Stats': {'Description': 'An aggressive striped bark scorpion with special abilities. It can drop an O.R.C. Receiver on death as well as its creature parts.', 'Tier': 4, 'Health': None, 'Weaknesses': {'Smashing': 15}, 'Resistances': {'Fresh': 50, 'Slashing': 25}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Venom': 50}, 'BuildupDamageResistance': {'Venom': 75}, 'BuildupImmunities': ['Chill'], 'Weakpoints': ['Rump', 'Stinger'], 'StunThreshold': 120, 'StunCooldown': '4 sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': None, 'Rare': None},
        'Spawns': {'Environments': ['Gnarly Bark', 'Cut Lass Stash'], 'MixRs': ['Skunk Pond Area MIX.R']},
    },
    'O.R.C. Termite Soldier': {
        'Stats': {'Description': None, 'Tier': None, 'Health': None, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Angry', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': None, 'Rare': None},
        'Spawns': {'Environments': None, 'MixRs': None},
    },
    'O.R.C. Termite Worker': {
        'Stats': {'Description': None, 'Tier': None, 'Health': None, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Angry', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': None, 'Rare': None},
        'Spawns': {'Environments': None, 'MixRs': None},
    },
    'O.G.R.R. Northern Scorpion': {
        'Stats': {'Description': 'A Northern Scorpion pumped up with bizarre strength. They are resistant to the flavor of their mutation.', 'Tier': None, 'Health': None, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Angry', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': ["Buffin' Gland", 'Northern Scorpion Chunk', 'Northern Scorpion Pincer', 'Northern Scorpion Stinger', 'Scorpion Venom', 'Stabby Stinger'], 'Rare': None},
        'Spawns': {'Environments': ['Vine-filled planter on southern Greenhouse shelves', 'Eastern rose garden in Statue Area after unleashing'], 'MixRs': []},
    },
    'O.G.R.R. Blue Butterfly': {
        'Stats': {'Description': 'A blue butterfly juiced up by science in bizarre ways. They are resistant to the flavor of their mutation.', 'Tier': None, 'Health': None, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Angry', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': ["Buffin' Gland", 'Blue Butterfly Chunk', 'Blue Butterfly Scales', 'Blue Butterfly Wing', 'Shivering Scale'], 'Rare': None},
        'Spawns': {'Environments': ['Top of Ice Cream Cart after unleashing'], 'MixRs': []},
    },
    'O.G.R.R. Ladybug': {
        'Stats': {'Description': 'A unnaturally powerful ladybug. They are resistant to the flavor of their mutation.', 'Tier': None, 'Health': None, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Angry', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': ["Buffin' Gland", 'Ladybug Head', 'Ladybug Part'], 'Rare': None},
        'Spawns': {'Environments': ['Top of Picnic Table portable cooler after unleashing'], 'MixRs': []},
    },
    'O.G.R.R. Diving Bell Spider': {
        'Stats': {'Description': None, 'Tier': None, 'Health': None, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Angry', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': ["Buffin' Gland", 'Diving Bell Spider Chunk', 'Web Fiber'], 'Rare': None},
        'Spawns': {'Environments': ['Cave in Skunk Pond by Rubber Duck #2'], 'MixRs': []},
    },
    'O.G.R.R. Cricket': {
        'Stats': {'Description': 'A genetically modifed cricket teeming with unusual power. They are resistant to the flavor of their mutation.', 'Tier': None, 'Health': None, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Angry', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': ["Buffin' Gland", 'Cricket Drumstick', 'Cricket Head', 'Cricket Part', 'Fabulous Femur'], 'Rare': None},
        'Spawns': {'Environments': ['Solar panel on Pumpkin Patch trellis after unleashing'], 'MixRs': []},
    },
    'O.G.R.R. Rust Beetle': {
        'Stats': {'Description': 'An experimental rust beetle that can do what normal rust beetles cannot. They are resistant to the flavor of their mutation.', 'Tier': None, 'Health': None, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Angry', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': ["Buffin' Gland", 'Boiling Gland', 'Rust Beetle Parts'], 'Rare': None},
        'Spawns': {'Environments': ['Candy Processing Facility', 'Wooden crate in Veggie Garden after unleashing'], 'MixRs': []},
    },
    'O.G.R.R. Pincher Earwig': {
        'Stats': {'Description': 'A pincher earwig genetically modified to be extra dangerous. They are resistant to the flavor of their mutation.', 'Tier': None, 'Health': None, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Angry', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': ["Buffin' Gland", 'Earwig Head', 'Earwig Part', 'Earwig Pincer', 'Pincer Pincher'], 'Rare': None},
        'Spawns': {'Environments': ['Scarecrow head', 'Lake of Tang Cave after unleashing'], 'MixRs': []},
    },
    'O.G.R.R. Whipper Earwig': {
        'Stats': {'Description': 'A whipper earwig with unholy, hard to describe powers. They are resistant to the flavor of their mutation.', 'Tier': None, 'Health': None, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Angry', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': ["Buffin' Gland", 'Earwig Head', 'Earwig Part', 'Earwig Pincer', 'Pincer Pincher'], 'Rare': None},
        'Spawns': {'Environments': ['Scarecrow head', 'Lake of Tang Cave after unleashing'], 'MixRs': []},
    },
    'O.G.R.R. Wasp': {
        'Stats': {'Description': 'An extra powerful and bizarre wasp. They are resistant to the flavor of their mutation.', 'Tier': None, 'Health': None, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Angry', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': ["Buffin' Gland", 'Pollen', 'Wasp Leg', 'Wasp Shell'], 'Rare': None},
        'Spawns': {'Environments': ['Crate on shelf in Greenhouse Surroundings after unleashing'], 'MixRs': []},
    },
    'O.G.R.R. Wasp Drone': {
        'Stats': {'Description': 'A wasp drone modified into something even more terrible. They are resistant to the flavor of their mutation.', 'Tier': None, 'Health': None, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Angry', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': ["Buffin' Gland", 'Pollen', 'Wasp Leg', 'Wasp Shell'], 'Rare': None},
        'Spawns': {'Environments': ['Crate on shelf in Greenhouse Surroundings after unleashing'], 'MixRs': []},
    },
    'O.G.R.R. Praying Mantis Nymph': {
        'Stats': {'Description': 'A praying mantis nymph unlike any found in nature. They are resistant to the flavor of their mutation.', 'Tier': None, 'Health': None, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Angry', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': ["Buffin' Gland", 'Cleaving Claw', 'Praying Mantis Chunk', 'Praying Mantis Claw', 'Praying Mantis Head'], 'Rare': None},
        'Spawns': {'Environments': ['Punch-O box south of Entrance Area snackbar after unleashing'], 'MixRs': []},
    },
    'O.G.R.R. Wolf Spider': {
        'Stats': {'Description': 'A wolf spider that was not created by God or evolution but super science. They are resistant to the flavor of their mutation.', 'Tier': None, 'Health': None, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Angry', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': ["Buffin' Gland", 'Spider Venom', 'Wolf Spider Chunk', 'Wolf Spider Fang'], 'Rare': None},
        'Spawns': {'Environments': ['Top of northern Fire Pit hedge after unleashing'], 'MixRs': []},
    },
    'O.G.R.R. Tiger Mosquito': {
        'Stats': {'Description': None, 'Tier': None, 'Health': None, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Angry', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': ["Buffin' Gland", 'Mosquito Blood Sack', 'Tiger Mosquito Beak'], 'Rare': None},
        'Spawns': {'Environments': ['Cluster of lily pads on Skunk Pond surface after unleashing'], 'MixRs': []},
    },
    'O.G.R.R. Green Shield Bug': {
        'Stats': {'Description': None, 'Tier': None, 'Health': None, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Angry', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': ["Buffin' Gland", 'Green Shield Bug Parts', 'Super Stink Sack'], 'Rare': None},
        'Spawns': {'Environments': ['Spilled gas canister in Bridge area after unleashing'], 'MixRs': []},
    },
    'O.G.R.R. Toe Biter': {
        'Stats': {'Description': None, 'Tier': None, 'Health': None, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Angry', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': ["Buffin' Gland", 'Toe Biter Claw', 'Toe Biter Shell'], 'Rare': None},
        'Spawns': {'Environments': ['Cinder block on Pergola Area wooden pallet', 'Sunken log at bottom of Skunk Pond'], 'MixRs': []},
    },
    'O.G.R.R. Striped Bark Scorpion': {
        'Stats': {'Description': None, 'Tier': None, 'Health': None, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Angry', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': ["Buffin' Gland", 'Scorpion Venom', 'Stabby Stinger', 'Striped Scorpion Chunk', 'Striped Scorpion Pincer', 'Striped Scorpion Stinger'], 'Rare': None},
        'Spawns': {'Environments': ['Deep canyon at Gnarly Bark roots after unleashing'], 'MixRs': []},
    },
    'O.G.R.R. Toe Biter Leviathan': {
        'Stats': {'Description': 'An abominable toe biter leviathan even by toe biter standards. They are resistant to the flavor of their mutation. Drops toe biter venom on death.', 'Tier': None, 'Health': None, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Angry', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': ["Buffin' Gland", 'Toe Biter Claw', 'Toe Biter Head', 'Toe Biter Shell', 'Toe Biter Venom', 'Tickled Toenail'], 'Rare': None},
        'Spawns': {'Environments': ['Monitoring Station area, at the end of the puzzle leading toward the final lab chamber'], 'MixRs': []},
    },
    'O.G.R.R. Termite King': {
        'Stats': {'Description': None, 'Tier': None, 'Health': None, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': None, 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Angry', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': ["Buffin' Gland", 'Kingly Memento', 'Termite Part', 'Termite Chompers', 'Termite King Carapace'], 'Rare': None},
        'Spawns': {'Environments': ['Thoughtless Skritch Fight (summoned)', 'One-way rocky chamber deep inside Woodpile after unleashing'], 'MixRs': []},
    },
    'Masked Stranger': {
        'Stats': {'Description': 'An enigmatic figure, will test your mettle in combat. May drop unique items if defeated.', 'Tier': None, 'Health': None, 'Weaknesses': None, 'Resistances': None, 'BuildupWeaknesses': None, 'BuildupResistances': 'Angry', 'BuildupDamageResistance': None, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': None, 'StunCooldown': None},
        'Combat': {'Aggression': 'Angry', 'Attacks': None, 'InflictedDamageTypes': None, 'InflictedStatusEffects': None},
        'Drops': {'Standard': None, 'Rare': None},
        'Spawns': {'Environments': None, 'MixRs': None},
    },
    'Axl': {
        'Stats': {'Description': 'Axl roams the park. Drops tarantula chunks, fangs, talon, and venom on death.', 'Tier': 3, 'Health': 5000, 'Weaknesses': None, 'Resistances': {'Fresh': 50, 'Water': 35, 'Explosive': 50, 'Stabbing': 50}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Sizzle': 65, 'Chill': 75, 'Venom': 75, 'Woozy': 75}, 'BuildupDamageResistance': {'Venom': 90}, 'BuildupImmunities': None, 'Weakpoints': ['Rump'], 'StunThreshold': 100, 'StunCooldown': '40 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Walking Stomp': {'Damage': 1, 'DamageType': 'Smashing'}, 'Basic Bite': {'Damage': 95, 'DamageType': 'Smashing'}, '3-Bite Combo': {'Damage': 95, 'DamageType': 'Smashing'}, '3-Bite Combo Finishers': {'Damage': 95, 'DamageType': 'Smashing'}, 'Leg Stomp': {'Damage': 115, 'DamageType': 'Smashing'}, 'Back Buck': {'Damage': 150, 'DamageType': 'Smashing'}, 'Hair Wave': {'Damage': 100, 'DamageType': 'Smashing'}, 'Den Pounce': {'Damage': 999999, 'DamageType': 'Smashing'}, 'Charge': {'Damage': 100, 'DamageType': 'Smashing'}}, 'InflictedDamageTypes': ['Smashing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': None, 'Rare': None},
        'Spawns': {'Environments': None, 'MixRs': None},
    },
    'King Dozer': {
        'Stats': {'Description': 'A beast of a lizard! A chill pet but a super deadly foe.', 'Tier': None, 'Health': 7500, 'Weaknesses': None, 'Resistances': {'Spicy': 50, 'Slashing': 25, 'Water': 35, 'Explosive': 50}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Chill': 75, 'Tang': 75, 'Woozy': 90}, 'BuildupDamageResistance': None, 'BuildupImmunities': ['Sizzle Buildup'], 'Weakpoints': ['Eyes'], 'StunThreshold': 275, 'StunCooldown': '120 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Bite': {'Damage': 100, 'DamageType': 'Smashing'}, '3-Bite Combo': {'Damage': 100, 'DamageType': 'Smashing'}, 'Claw Sweep': {'Damage': 140, 'DamageType': 'Smashing'}, 'Stomp': {'Damage': 100, 'DamageType': 'Smashing'}, 'Tail Whip': {'Damage': 70, 'DamageType': 'Smashing'}, 'Eye Spicy Shot': {'Damage': 15, 'DamageType': 'Sizzling'}, 'Tongue Lick': {'Damage': 143, 'DamageType': 'Smashing'}, 'Claw Sweep Finisher': {'Damage': 145, 'DamageType': 'Smashing'}, 'Fire Breath': {'Damage': 15, 'DamageType': 'Sizzling'}}, 'InflictedDamageTypes': ['Sizzling', 'Smashing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Lizard Horn (2)', 'Lizard Scale (3-5)', 'Searing Stone (1)'], 'Rare': ['Lizard Horn (0-5)', 'Lizard Scale (0-9)', "King Dozer's Light (0-1)", 'Searing Stone (0-3)']},
        'Spawns': {'Environments': ['Greenhouse Surroundings'], 'MixRs': None},
    },
    'Masked Fighter': {
        'Stats': {'Description': "The terror of the park in fine fighting form. Whether astride her Broodmother mount or on foot, she's completely dangerous.", 'Tier': 3, 'Health': 1875, 'Weaknesses': {'Fresh': 10}, 'Resistances': {'Damage Phases': {'Phase 1': 50, 'Phase 2': 70}, 'Sour': 50, 'Water': 35}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Sizzle': 25, 'Woozy': 90}, 'BuildupDamageResistance': {'Venom': 50}, 'BuildupImmunities': None, 'Weakpoints': None, 'StunThreshold': 90, 'StunCooldown': '20 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'Charged Attack': {'Damage': 110, 'DamageType': ['Slashing', 'Sour']}, 'Leap Attack': {'Damage': 55, 'DamageType': ['Slashing', 'Sour']}, '3-Hit Combo': {'Damage': 40, 'DamageType': ['Slashing', 'Sour']}, '4-Hit Spin Combo': {'Damage': 40, 'DamageType': ['Slashing', 'Sour']}, '5-Hit Combo': {'Damage': 43, 'DamageType': ['Slashing', 'Sour']}}, 'InflictedDamageTypes': ['Slashing', 'Sour'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': None, 'Rare': None},
        'Spawns': {'Environments': ['Ominent Field Archives'], 'MixRs': None},
    },
    'Skritch': {
        'Stats': {'Description': "This centipede has been worshipped by the wood pile's termites and the occasional Ominent employee. You don't really get it.", 'Tier': 4, 'Health': 9000, 'Weaknesses': None, 'Resistances': {'Fresh': 75, 'Spicy': 75, 'Sour': 75, 'Stabbing': 75, 'Smashing': 75, 'Explosive': 50}, 'BuildupWeaknesses': None, 'BuildupResistances': {'Venom': 75}, 'BuildupDamageResistance': {'Venom': 90}, 'BuildupImmunities': ['Woozy'], 'Weakpoints': ['Gut'], 'StunThreshold': 100, 'StunCooldown': '25 Sec'},
        'Combat': {'Aggression': 'Angry', 'Attacks': {'3-Bite Combo': {'Damage': 125, 'DamageType': 'Smashing'}, 'Venomous 3-Bite Combo': {'Damage': 115, 'DamageType': 'Smashing'}, '5-Bite Combo': {'Damage': 120, 'DamageType': 'Smashing'}, 'Body Slam': {'Damage': 130, 'DamageType': 'Smashing'}, 'Chomp Emerge': {'Damage': 225, 'DamageType': 'Smashing'}, 'Roar Emerge': {'Damage': 125, 'DamageType': 'Smashing'}, 'Larva Eat': {'Damage': 125, 'DamageType': 'Smashing'}}, 'InflictedDamageTypes': ['Smashing'], 'InflictedStatusEffects': None},
        'Drops': {'Standard': ['Centipede Segment (3)', 'Centipede Antenna (1)', 'Centipede Venom (1)', 'Centipede Leg (3)'], 'Rare': ['Ichor of Dread (0-1)', 'Centipede Segment (0-11)', 'Centipede Antenna (0-1)', 'Centipede Venom (0-4)', 'Centipede Leg (0-9)']},
        'Spawns': {'Environments': ['Fire Pit'], 'MixRs': None},
    }
}

# This dictionary maps menu numbers and keywords to the database section, category, and display label used for each search.
MenuOptions = {
    "1": ("Combat", "Aggression", "Aggression"), 
    "AGGRESSION": ("Combat", "Aggression", "Aggression"),
    "AGGRESSION": ("Combat", "Aggression", "Aggression"),
    "2": ("Stats", "Tier", "Tier"),
    "TIER": ("Stats", "Tier", "Tier"),
    "3": ("Stats", "Weaknesses", "Weakness"),
    "WEAKNESS": ("Stats", "Weaknesses", "Weakness"),
    "4": ("Stats", "Resistances", "Resistance"),
    "RESISTANCE": ("Stats", "Resistances", "Resistance"),
    "5": ("Spawns", "Environments", "Spawn Location"),
    "SPAWNS": ("Spawns", "Environments", "Spawn Location")
}

# ==========

# This while True loop lets the user search creatures by category, select a result, and view its full data.
while True:
    print("=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=")
    print("\n            --==<{ Grounded 2 Creature Database }>==--")
    print("\nWelcome to the Grounded 2 Creature Database")
    print("(Please note that data comes from the wiki)\n")
    print("To start, please select your first search prompt:")
    print("1. Aggression  2. Tier  3. Weakness  4. Resistance  5. Spawns  6. Quit")
    Choice = input("\nChoose a search: ").strip().upper()

    # This if statement reads the user's choice, then assigns the Section, Category, and Label variables to the values in MenuOptions{} or terminates the program.
    if Choice in ("6", "QUIT"):
        print("\nThank you for using the Grounded 2 Creature Database!")
        break

    elif Choice in MenuOptions:
        Section, Category, Label = MenuOptions[Choice]

    else:
        print("\nInvalid selection.")
        continue

    # This section collects the available values for the selected category from every creature.
    Options = []
    for Data in CreatureDatabase.values():
        Values = Data.get(Section, {}).get(Category)

        if isinstance(Values, dict):
            Options.extend(Values.keys())

        elif isinstance(Values, list):
            Options.extend(Values)

        elif Values is not None:
            Options.append(Values)

    # This section removes duplicates, sorts the options, displays them, and prompts for a choice.
    Options = sorted(set(Options), key=str)

    if not Options:
        print(f"\nNo {Label.lower()} data is available.")
        continue

    print(f"\nAvailable {Label.lower()} options:")

    for Number, Option in enumerate(Options, 1):
        print(f"{Number}. {Option}")

    SearchValue = SelectOption(Options, "\nChoose an option, or enter RETURN: ")

    if SearchValue is None:
        continue

    # This line creates an empty list to store creatures matching the selected search value.
    Results = []

    # This for loop checks each creature for the selected value and records any matches.
    for Creature, Data in CreatureDatabase.items():
        Values = Data.get(Section, {}).get(Category)

        if isinstance(Values, (dict, list)):
            Match = SearchValue in Values

        else:
            Match = Values == SearchValue

        if Match:
            Results.append(Creature)
    
    if not Results:
        print("\nNo creatures were found.")
        continue

    # This section sorts and displays the matching creatures, then prompts the user to select one.
    Results.sort()
    print("\nMatching creatures:")

    for Number, Creature in enumerate(Results, 1):
        print(f"{Number}. {Creature}")

    SelectedCreature = SelectOption(Results, "\nChoose a creature, or enter RETURN: ")

    if SelectedCreature is None:
        continue

    print(f"\n--==<{SelectedCreature}>==--")

    # This for loop displays the selected creature’s data, formatting attacks, resistances, and other details.
    for Section, SectionData in CreatureDatabase[SelectedCreature].items():
        print(f"\n{Section}:")

        for Key, Value in SectionData.items():

            if Key == "Attacks" and isinstance(Value, dict):
                print("  Attacks:")

                for Attack, Details in Value.items():
                    print(f"  - {Attack}")

                    for Detail, DetailValue in Details.items():
                        print(f"    - {Detail}: {DetailValue}")

            elif Key in ("Weaknesses", "Resistances") and isinstance(Value, dict):
                Description = "damage increase" if Key == "Weaknesses" else "damage decrease"
                print(f"  {Key}:")

                for DamageType, Amount in Value.items():

                    if isinstance(Amount, dict):
                        print(f"  - {DamageType}:")

                        for Phase, Percent in Amount.items():
                            print(f"   - {Phase}: {Percent}% {Description}")

                    else:
                        print(f"   - {DamageType}: {Amount}% {Description}")

            elif isinstance(Value, list):
                print(f"   {Key}:")

                for Item in Value:
                    print(f"  - {Item}")

            elif isinstance(Value, dict):
                print(f"  {Key}:")

                for Item, Detail in Value.items():
                    print(f"   - {Item}: {Detail}")

            else:
                print(f"   {Key}: {Value}")

    input("\nPress ENTER to return to the main menu...")