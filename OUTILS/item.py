allRarities: list = ["common", "uncommon", "rare", "epic", "legendary"]
slotNames: list = ["weapon", "armor", "amulet"]

statKeys: list = [
    "phyStrength",
    "magicStrength",
    "phyDefense",
    "magicDefense",
    "spellAtk",
    "maxHealth",
    "maxMana",
]

statLabels: dict = {
    "phyStrength": "strength",
    "magicStrength": "magic strength",
    "phyDefense": "defence",
    "magicDefense": "magic defence",
    "spellAtk": "attack",
    "maxHealth": "max health",
    "maxMana": "max mana",
}

statDefaults: dict = {
    "phyStrength": 3,
    "magicStrength": 3,
    "phyDefense": 0,
    "magicDefense": 0,
    "spellAtk": 0,
    "maxHealth": 20,
    "maxMana": 0,
}

baseCapacity: int = 3


# ------------------------------------------------------------------ catalogue
items: dict = { #rename item_dict later 
# ------------------------------------------------------------------ purchasable weapons
    "sword": {
        "common": {"name": "Wooden Sword", "price": 10, "kind":"equipment", "slot": "weapon", "phyStrength": 1, "magicStrength":0, "possible attacks": ["Sword Attack", "Flamethrower", "Recursive Chainsaw", "Super-Duper Mega Attack"]},
        "uncommon": {"name": "Silver Sword", "price": 20, "kind":"equipment", "slot": "weapon", "phyStrength": 10, "magicStrength":3, "possible attacks": ["Sword Attack", "Flamethrower", "Recursive Chainsaw", "Super-Duper Mega Attack"]},
        "rare": {"name": "Steelix Sword", "price": 35, "kind":"equipment", "slot": "weapon", "phyStrength": 20, "magicStrength":14, "possible attacks": ["Sword Attack", "Flamethrower", "Recursive Chainsaw", "Super-Duper Mega Attack"]},
        "epic": {"name": "Blade of Heart", "price": 65, "kind":"equipment", "slot": "weapon", "phyStrength": 40, "magicStrength":40, "possible attacks": ["Sword Attack", "Flamethrower", "Recursive Chainsaw", "Super-Duper Mega Attack"]},
        "legendary": {"name": "Lucky Sword", "price": 125, "kind":"equipment", "slot": "weapon", "phyStrength": 60, "magicStrength":67, "possible attacks": ["Sword Attack", "Flamethrower", "Recursive Chainsaw", "Super-Duper Mega Attack"]}
    },
    "bow": {
        "common": {"name": "Wooden Bow", "price": 12, "kind":"equipment", "slot": "weapon", "phyStrength": 1, "magicStrength":0, "possible attacks": ["Bow Attack", "Poison Arrow", "Arcane Bolt", "Super-Duper Mega Attack"]},
        "uncommon": {"name": "BowBow", "price": 22, "kind":"equipment", "slot": "weapon", "phyStrength": 15, "magicStrength":12, "possible attacks": ["Bow Attack", "Poison Arrow", "Arcane Bolt", "Super-Duper Mega Attack"]},
        "rare": {"name": "Long Bow", "price": 40, "kind":"equipment", "slot": "weapon", "phyStrength": 25, "magicStrength":20, "possible attacks": ["Bow Attack", "Poison Arrow", "Arcane Bolt", "Super-Duper Mega Attack"]},
        "epic": {"name": "Windforce Bow", "price": 72, "kind":"equipment", "slot": "weapon", "phyStrength": 35, "magicStrength":42, "possible attacks": ["Bow Attack", "Poison Arrow", "Arcane Bolt", "Super-Duper Mega Attack"]},
        "legendary": {"name": "Heartseeker", "price": 138, "kind":"equipment", "slot": "weapon", "phyStrength": 50, "magicStrength":69, "possible attacks": ["Bow Attack", "Poison Arrow", "Arcane Bolt", "Super-Duper Mega Attack"]}
    },
    "staff": {
        "common": {"name": "Wooden Stick", "price": 10, "kind":"equipment", "slot": "weapon", "magicStrength": 1, "phyStrength": 0, "possible attacks": ["Stick Attack", "Mighty Punch", "Fireball", "Super-Duper Mega Attack"]},
        "uncommon": {"name": "Basic Staff", "price": 20, "kind":"equipment", "slot": "weapon", "magicStrength": 15, "phyStrength": 12, "possible attacks": ["Stick Attack", "Mighty Punch", "Fireball", "Super-Duper Mega Attack"]},        
        "rare": {"name": "Crystal Staff", "price": 35, "kind":"equipment", "slot": "weapon", "magicStrength": 25, "phyStrength": 18, "possible attacks": ["Stick Attack", "Mighty Punch", "Fireball", "Super-Duper Mega Attack"]},
        "epic": {"name": "Runed Staff", "price": 65, "kind":"equipment", "slot": "weapon", "magicStrength": 40, "phyStrength": 30, "possible attacks": ["Stick Attack", "Mighty Punch", "Fireball", "Super-Duper Mega Attack"]},
        "legendary": {"name": "Recursive Staff", "price": 125, "kind":"equipment", "slot": "weapon", "magicStrength": 60, "phyStrength": 60, "possible attacks": ["Stick Attack", "Mighty Punch", "Fireball", "Super-Duper Mega Attack"]}
    },
# ------------------------------------------------------------------- purchasable armor
    "armor": {
        "common": {"name": "Leather Jacket", "price": 12, "kind":"equipment", "slot": "armor", "phyDefense": 2, "magicDefense": 2},
        "uncommon": {"name": "Bulletproof Vest", "price": 20, "kind":"equipment", "slot": "armor", "phyDefense": 4, "magicDefense": 4},
        "u-uncommon": {"name": "Silver Armor", "price": 20, "kind":"equipment", "slot": "armor", "phyDefense": 5, "magicDefense": 5},
        "rare": {"name": "Serpent Armor", "price": 40, "kind":"equipment", "slot": "armor", "phyDefense": 15, "magicDefense": 13},
        "epic": {"name": "Mighty Armor", "price": 75, "kind":"equipment", "slot": "armor", "phyDefense": 30, "magicDefense": 25},
        "legendary": {"name": "Bedrock Armor", "price": 145, "kind":"equipment", "slot": "armor", "phyDefense": 50, "magicDefense": 50}
    },
    "amulet": {
        "common": {"name": "Copper Amulet", "price": 12, "kind":"equipment", "slot": "amulet",  "maxMana": 2, "maxStamina": 2},
        "uncommon": {"name": "Silver Amulet", "price": 25, "kind":"equipment", "slot": "amulet", "maxMana": 5, "maxStamina": 5},
        "rare": {"name": "Gold Amulet", "price": 45, "kind":"equipment", "slot": "amulet", "maxMana": 8, "maxStamina": 8},
        "epic": {"name": "Ruby Amulet", "price": 90, "kind":"equipment", "slot": "amulet", "maxMana": 12, "maxStamina": 12},
        "legendary": {"name": "Soulstone Amulet", "price": 165, "kind":"equipment", "slot": "amulet", "maxMana": 17, "maxStamina": 17},
        "special": {"name": "Amulet of Life", "price": 100, "kind":"equipment", "slot": "amulet", "use":{"rebirth":1}, "desc":"it can save you from death"}
    },
# ------------------------------------------------------------------- purcharable consumables
    "healthPotion": {
        "common": {"name": "Small Health Potion", "price": 9, "kind":"potion", "use": {"health": 20}},
        "uncommon": {"name": "Health Potion", "price": 18, "kind":"potion", "use": {"health": 40}},
        "rare": {"name": "Greater Health Potion", "price": 32, "kind":"potion", "use": {"health": 70}},
        "epic": {"name": "Mega Health Potion", "price": 54, "kind":"potion", "use": {"health": 120}},
        "legendary": {"name": "Dev Gods Health Potion", "price": 90, "kind":"potion", "use": {"health": 200}}
    },
    "manaPotion": {
        "common": {"name": "Small Mana Potion", "price": 9, "kind":"potion", "use": {"mana": 10}},
        "uncommon": {"name": "Mana Potion", "price": 18, "kind":"potion", "use": {"mana": 20}},
        "rare": {"name": "Greater Mana Potion", "price": 32, "kind":"potion", "use": {"mana": 35}},
        "epic": {"name": "Arcane Elixir", "price": 54, "kind":"potion", "use": {"mana": 60}},
        "legendary": {"name": "Star Draught", "price": 90, "kind":"potion", "use": {"mana": 100}}
    },
    "staminaPotion": {
        "common": {"name": "Small Stamina Potion", "price": 9, "kind":"potion", "use": {"stamina": 10}},
        "uncommon": {"name": "Stamina Potion", "price": 18, "kind":"potion", "use": {"stamina": 20}},
        "rare": {"name": "Greater Stamina Potion", "price": 32, "kind":"potion", "use": {"stamina": 35}},
        "epic": {"name": "Arcamina Elixir", "price": 54, "kind":"potion", "use": {"stamina": 60}},
        "legendary": {"name": "Stam' Draught", "price": 90, "kind":"potion", "use": {"stamina": 100}}
    },
# -------------------------------------------------------------------- single-rarity items (quest, drops)
    "silverKey": {"common": {"name": "Silver Key", "price": 12, "kind":"other", "desc": "opens the locked door on floor 1"}},
    "jelly": {"common": {"name": "Jelly", "kind":"potion", "price": 2, "use": {"health": 10}, "desc": "heals a little when eaten."}},
    "bone": {"common": {"name": "Bone", "kind":"enemy drop", "price": 10, "desc": "kinda useless, you can sell it though."}},
# -------------------------------------------------------------------- floor 1 drops

    "rageChili": {"common": {"name": "Rage Chili", "kind":"other", "price": 50, "desc": "special attack meant to be dropped by the pirate, stored as a trophy for this version"}},
    "dungeonKey": {"common": {"name": "Dungeon Key", "price": 12, "kind":"other", "desc": "allows escaping the mini-dungeon loop after 47"}},
    "luckySword": {"legendary": {"name": "Lucky Sword", "price": 0, "kind":"equipment","slot": "weapon", "spellAtk": 12, "possible attacks": ["Stick Attack", "Mighty Punch", "Fireball", "Super-Duper Mega Attack","Sword Attack", "Flamethrower", "Recursive Chainsaw","Bow Attack", "Poison Arrow", "Arcane Bolt"], "desc": "meant to be found in the secret room (81). given in shop 3 as a temporary solution."}},
# -------------------------------------------------------------------- floor 2 drop

    "divingSuit": {"common": {"name": "Diving Suit", "price": 60, "kind":"equipment", "slot":"armor", "phyDefense": 5, "desc": "lets you dive in the lake"}},
    "oxygenFlask": {"common": {"name": "Oxygen Flask", "price": 20, "kind":"equipment","use": {"air": 1}, "desc": "one dive's worth of air"}},
    "harpoon": {"common": {"name": "Harpoon", "price": 35, "kind":"equipment", "slot": "weapon", "spellAtk": 6, "desc": "hurts the lake fish badly"}},
    "monsterFang": {"common": {"name": "Monster Fang", "kind":"enemy drop", "price": 8, "desc": "a trophy, sell it"}},
    "goblin's tooth": {"common": {"name": "Goblin's tooth", "kind":"enemy drop", "price": 5, "desc": "a trophy, sell it"}},
    "antidote": {"common": {"name": "Antidote", "price": 8, "kind":"potion", "use": {"clear": "poisoned"}, "desc": "clears poison"}}
# -------------------------------------------------------------------- floor 3 drops + currently unreleased

}

def fetchItemFromName(name:str):
    res = {}
    for itemType in items:
        for rarity in items[itemType]:
            if items[itemType][rarity]["name"] == name:
                res = items[itemType][rarity]
            
    return res