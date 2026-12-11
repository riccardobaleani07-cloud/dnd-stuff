from npc_static_data.enums import Size, MagicSource, ArmorType, Wealth


# That's the map for modify the base attributes
# This file defines stat modifiers using a two-layer system: application mode and expression evaluation.
'''
Each modifier has an "apply" field and an "expr" field.
The "expr" field is a pure expression tree. It does not mutate any values. It evaluates recursively from the innermost operations outward and returns a single result. Expressions may contain:

"const" — a constant value
"stat" — a reference to a stat (including "old_self" for the current value before modification)
"op?" — an operation applied to a list of values (you write the operation name as the key, and the value can be  asingle value or a list of values, which can themselves be expressions)
Supported expression operations include "add", "inverse" (is like add, but adds the inverse of the value, value*-1), "multiply", "divide", "rd_choice", "max" and "min". Each operation applies only to its listed values (skipping invalid ones) and returns the computed result. Operations do not implicitly reference previous results or external state.

The "apply" field defines how the evaluated expression result is applied to the target stat:

"add" → old_stat += result
"multiply" → old_stat *= result
"subtract" → old_stat -= result
"divide" → old_stat /= result
"replace" → old_stat = result

Evaluation rules:
Expressions are resolved inside → outside.
There is no implicit inclusion of "old_stat" in expressions. It must be referenced explicitly if needed.
Modifier application order is deterministic and follows the order defined in the data.

This separation ensures that expressions remain pure calculations, while the "apply" mode controls how their results affect the stat.
'''
# Example usage:
# {"apply": "replace", "expr": [{"max": [{"const": ArmorType.UNARMORED}, {"stat": "armors"}]}]}
#
# Constants may be numbers, strings, enums, lists, or tuples.
# Tuples are treated as atomic values (single constants), even if they contain multiple components.
# They are mainly used to represent perks with structured data, such as:
#   ("darkvision", 60, "ft")
#   ("hold breath", 15, "minutes")
#
# When multiple tuples with the same perk name (first element) appear in a list,
# they are automatically reduced to the one with the highest numeric value.
# For example:
#   ("darkvision", 60, "ft")
#   ("darkvision", 120, "ft")
# will resolve to:
#   ("darkvision", 120, "ft")
#
# Tuples with different names are treated as distinct perks, even if they are conceptually related:
#   ("darkvision", 60, "ft")
#   ("darkvision (underground only)", 180, "ft")
# These will NOT be merged.
# WARNING: the measurement unit (third element) is NEVER considered in operations, it is mandatory to keep it consistent for the same perk type to ensure coherence. For now, distances are in ft and times are in minutes.

# When any list is mentioned, it means that it should be rolled from the items in that list, because the list name is a placeholder.



# Objects that can plausibly be associated with almost any employment.
# These represent employment status, identity, authorization, or organization.

retired_employment_equipment_list = [
    "retirement certificate",
    "old work identification",
    "retired rank insignia",
    "old membership card",
    "former workplace key",
    "old professional license",
    "old work ledger",
    "old appointment letter",
    "letter of recommendation",
    "former employer's seal",
    "old pay record",
    "workplace keepsake",
    "old uniform"
]
advisor_equipment_list = [
    "official appointment letter",
    "advisor's credentials",
    "rank insignia",
    "official seal",
    "institutional seal",
    "sealed correspondence",
    "appointment notice",
    "official pass",
    "meeting schedule",
    "advisory notes",
    "case files",
    "recommendation letter",
    "professional credentials"
]
worker_employment_equipment_list = [
    "employee badge",
    "workplace key",
    "locker key",
    "work uniform",
    "work apron",
    "work gloves",
    "protective goggles",
    "protective mask",
    "work satchel",
    "document folder",
    "personal work ledger",
    "work schedule",
    "pay record",
    "workplace pass"
]
apprentice_equipment_list = [
    "apprenticeship contract",
    "student identification",
    "student handbook",
    "training notebook",
    "lesson notes",
    "practice journal",
    "master's recommendation",
    "unfinished training project",
    "set of practice materials",
    "school/ guild assignment"
]
employment_document_list = [
    "employement contract",
    "work identification",
    "professional license",
    "work permit",
    "membership card",
    "employee badge",
    "rank insignia",
    "official appointment letter",
    "letter of recommendation",
    "professional certificate",
    "qualification certificate",
    "workplace pass",
    "travel pass",
    "official seal",
    "sealed work correspondence",
    "appointment notice",
    "work schedule",
    "pay record",
    "personal work ledger"
]
wizard_cantrip_list = [
    "acid splash",
    "chill touch",
    "dancing lights",
    "fire bolt",
    "light",
    "mage hand",
    "mending",
    "message",
    "minor illusion",
    "poison spray",
    "prestidigitation",
    "ray of frost",
    "shocking grasp",
    "thunderclap",
    "true strike",
]
martial_weapon_list = [
    # Official 2024 Martial weapons
    "battleaxe",
    "flail",
    "glaive",
    "greataxe",
    "greatsword",
    "halberd",
    "lance",
    "longsword",
    "maul",
    "morningstar",
    "pike",
    "rapier",
    "scimitar",
    "shortsword",
    "trident",
    "warhammer",
    "war pick",
    "whip",

    "hand crossbow",
    "heavy crossbow",
    "longbow",
    "musket",
    "pistol",

    # Ertemisi firearms
    "scroll pistol II",
    "scroll pistol III",

    "elemental rifle (fire)",
    "elemental rifle (cold)",
    "elemental rifle (lightning)",
    "elemental rifle (acid)",
    "elemental rifle (poison)",

    # Specialized but non-exotic weapons
    "shuriken",
    "nunchaku",
    "kama",
    "tonfa",
    "kukri",
    "estoc",
    "sabre",
]
druid_cantrip_list = [
    "druidcraft",
    "elementalism",
    "guidance",
    "mending",
    "message",
    "poison spray",
    "produce flame",
    "resistance",
    "shillelagh",
    "spare the dying",
    "starry wisp",
    "thorn whip",
    "thunderclap"
]
simple_weapon_list = [
    # Standard D&D
    "club",
    "dagger",
    "greatclub",
    "handaxe",
    "javelin",
    "light hammer",
    "mace",
    "quarterstaff",
    "sickle",
    "spear",
    "light crossbow",
    "shortbow",
    "sling",
    "blowgun",
    "dart",
    "net",

    # Ertemisi
    "boomerang",
    "scroll pistol I",
]
random_skill_list = [
    "acrobatics",
    "animal handling",
    "arcana",
    "athletics",
    "deception",
    "history",
    "insight",
    "intimidation",
    "investigation",
    "medicine",
    "nature",
    "perception",
    "performance",
    "persuasion",
    "religion",
    "sleight of hand",
    "stealth",
    "survival",
]
exotic_weapon_list = [
    # Exotic firearms
    "scroll pistol IV",
    "scroll pistol V",

    "spellweaver I",
    "spellweaver II",
    "spellweaver III",

    "Aegis-Breaker", # Massive weapon, magical barrier breaker
    "Longreach", # Massive range, good penetration
    "Blackpiercer", # Military grade precision and penetration

    # Those are less common elemental rifles
    "elemental rifle (force)",
    "elemental rifle (necrotic)",
    "elemental rifle (psychic)",
    "elemental rifle (radiant)",
    "elemental rifle (thunder)",

    # Unusual melee weapons
    "scythe",
    "chakram",
    "kusarigama",
    "meteor hammer",
    "rope dart",
    "urumi",
    "hook sword",
    "war fan",
    "shuriken",
    "chain whip",
    "chain blade",
    "ring blade",
    "saw blade",
    "drill lance",
    "tonfa",
    "nine-section staff",
    "three-section staff",
    "bladed yo-yo",
    "spiked ball-and-chain",
    "pata",
    "cestus",
    "knuckle dusters",

    # Distinctive fictional weapon concepts
    "lightsaber",
    "electric whip",
    "gravity hammer",
    "magnetic repulsor",
    "monofilament wire blade",
    "vibroblade",
    "sonic weapon",
    "portable railgun",
    "plasma caster",
    "disintegration ray",
    "energy disc",

    # Weird mechanical weapons
    "circular saw",
    "knife launcher",
    "mechanical claw",
    "spring blade",
    "piston hammer",
    "chain saw",
    "drill mechanism",
    "flamethrower",
    "kinetic gauntlet",
    "telescoping spear"
]
random_weapon_list = (simple_weapon_list + martial_weapon_list + exotic_weapon_list)
random_toolkit_list = [
    # Artisan's tools
    "alchemist's supplies",
    "brewer's supplies",
    "calligrapher's supplies",
    "carpenter's tools",
    "cartographer's tools",
    "cobbler's tools",
    "cook's utensils",
    "glassblower's tools",
    "jeweler's tools",
    "leatherworker's tools",
    "mason's tools",
    "painter's supplies",
    "potter's tools",
    "smith's tools",
    "tinker's tools",
    "weaver's tools",
    "woodcarver's tools",

    # Other tools/kits
    "disguise kit",
    "forgery kit",
    "herbalism kit",
    "navigator's tools",
    "poisoner's kit",
    "thieves' tools",

    # Vehicles
    "land vehicles (dependent on the setting)",
    "water vehicles (dependent on the setting)",
    "air vehicles (dependent on the setting)"
]
random_damage_type_list = [
    "acid",
    "bludgeoning",
    "cold",
    "fire",
    "force",
    "lightning",
    "necrotic",
    "piercing",
    "poison",
    "psychic",
    "radiant",
    "slashing",
    "thunder"
]
musical_instrument_list = [
    # D&D
    "bagpipes",
    "drum",
    "dulcimer",
    "flute",
    "lute",
    "lyre",
    "horn",
    "pan flute",
    "shawm",
    "viol",

    # Additional real-world instruments
    "accordion",
    "banjo",
    "clarinet",
    "harp",
    "oboe",
    "organ",
    "piano",
    "recorder",
    "saxophone",
    "trumpet",
    "trombone",
    "tuba",
    "cello",
    "double bass",
    "violin",
    "mandolin",
    "guitar",
    "ukulele",
    "xylophone",
]
first_level_spell = [
    "alarm",
    "animal friendship",
    "armor of agathys",
    "arms of hadar",
    "bane",
    "bless",
    "burning hands",
    "charm person",
    "chromatic orb",
    "color spray",
    "command",
    "compelled duel",
    "comprehend languages",
    "create or destroy water",
    "cure wounds",
    "detect evil and good",
    "detect magic",
    "detect poison and disease",
    "disguise self",
    "dissonant whispers",
    "divine favor",
    "divine smite",
    "ensnaring strike",
    "entangle",
    "expeditious retreat",
    "faerie fire",
    "false life",
    "feather fall",
    "find familiar",
    "fog cloud",
    "goodberry",
    "grease",
    "guiding bolt",
    "hail of thorns",
    "healing word",
    "hellish rebuke",
    "heroism",
    "hunter's mark",
    "ice knife",
    "identify",
    "illusory script",
    "inflict wounds",
    "jump",
    "longstrider",
    "mage armor",
    "magic missile",
    "protection from evil and good",
    "purify food and drink",
    "ray of sickness",
    "sanctuary",
    "searing smite",
    "shield",
    "shield of faith",
    "silent image",
    "sleep",
    "speak with animals",
    "tasha's hideous laughter",
    "tenser's floating disk",
    "thunderous smite",
    "thunderwave",
    "unseen servant",
    "witch bolt",
    "wrathful smite"
]
second_level_spell = [
    "aid",
    "alter self",
    "animal messenger",
    "arcane lock",
    "arcane vigor",
    "augury",
    "barkskin",
    "beast sense",
    "blindness/deafness",
    "blur",
    "calm emotions",
    "cloud of daggers",
    "continual flame",
    "cordon of arrows",
    "crown of madness",
    "darkness",
    "darkvision",
    "detect thoughts",
    "enhance ability",
    "enlarge/reduce",
    "enthrall",
    "find steed",
    "find traps",
    "flame blade",
    "flaming sphere",
    "gentle repose",
    "gust of wind",
    "heat metal",
    "hold person",
    "invisibility",
    "knock",
    "lesser restoration",
    "levitate",
    "locate animals or plants",
    "locate object",
    "magic mouth",
    "magic weapon",
    "melf's acid arrow",
    "mirror image",
    "misty step",
    "moonbeam",
    "nystul's magic aura",
    "pass without trace",
    "phantasmal force",
    "prayer of healing",
    "protection from poison",
    "ray of enfeeblement",
    "rope trick",
    "scorching ray",
    "see invisibility",
    "shatter",
    "shining smite",
    "silence",
    "spider climb",
    "spike growth",
    "spiritual weapon",
    "suggestion",
    "summon beast",
    "warding bond",
    "web",
    "zone of truth"
]
cleric_cantrip_list = [
    "guidance",
    "light",
    "mending",
    "resistance",
    "sacred flame",
    "spare the dying",
    "thaumaturgy",
    "toll the dead",
    "word of radiance"
]
giant_element_list = [
    "acid",
    "cold",
    "fire",
    "lightning",
    "poison",
    "thunder"
]
draconic_ancestory_list = [
    # Chromatic
    "black dragon (acid damage)",
    "blue dragon (lightning damage)",
    "green dragon (poison damage)",
    "red dragon (fire damage)",
    "white dragon (cold damage)",

    # Metallic
    "brass dragon (fire damage)",
    "bronze dragon (lightning damage)",
    "copper dragon (acid damage)",
    "gold dragon (fire damage)",
    "silver dragon (cold damage)",

    # Gem
    "amethyst dragon (force damage)",
    "crystal dragon (radiant damage)",
    "emerald dragon (psychic damage)",
    "sapphire dragon (thunder damage)",
    "topaz dragon (necrotic damage)",
]
plantfolk_vulnerability_list = [
    "poppy (fire damage)",
    "blue orchid (cold damage)",
    "allium (poison damage)",
    "azure bluet (radiant damage)",
    "red tulip (fire damage)",
    "orange tulip (fire damage)",
    "white tulip (necrotic damage)",
    "pink tulip (psychic damage)",
    "oxeye daisy (radiant damage)",
    "cornflower (cold damage)",
    "lily of the valley (poison damage)",
    "dandelion (thunder damage)",
    "sunflower (radiant damage)",
    "wither rose (necrotic damage)",
    "torchflower (fire damage)",
    "pitcher plant (acid damage)",
    "spore blossom (poison damage)",
    "cactus flower (fire damage)",
    "chorus flower (force damage)"
]
aasimar_transformation_list = [
    "Radiant Soul (Bonus Action; lasts 1 minute; once per Long Rest; gain a flying speed of 30 ft; once on each of your turns when you deal damage to a creature with an attack or spell, deal extra radiant damage equal to your Proficiency Bonus)",
    
    "Radiant Consumption (Bonus Action; lasts 1 minute; once per Long Rest; emit bright light in a 10-ft radius and dim light for another 10 ft; once on each of your turns when you deal damage to a creature with an attack or spell, deal extra radiant damage equal to your Proficiency Bonus; at the end of each of your turns, each creature within 10 ft takes radiant damage equal to your Proficiency Bonus)",
    
    "Necrotic Shroud (Bonus Action; lasts 1 minute; once per Long Rest; once on each of your turns when you deal damage to a creature with an attack or spell, deal extra necrotic damage equal to your Proficiency Bonus; creatures of your choice within 10 ft that can see you must succeed on a Charisma saving throw against your spell save DC or become Frightened until the end of your next turn)"
]
lycantrope_natural_weapons_list = [
    # Bites
    "bite (1d6 piercing damage)",
    "bite (1d8 piercing damage)",
    "bite (2d6 piercing damage)",
    "venomous bite (1d6 piercing damage + 1d6 poison damage)",
    "venomous bite (1d8 piercing damage + 1d8 poison damage)",
    "frost bite (1d6 piercing damage + 1d4 cold damage)",
    "necrotic bite (1d8 piercing damage + 1d4 necrotic damage)",
    "vampiric bite (1d6 piercing damage; regain HP equal to the piercing damage dealt)",
    "serrated bite (1d8 piercing damage; on hit, grapple the target)",
    "void bite (1d8 piercing damage + 1d6 psychic damage)",
    "acid bite (1d6 piercing damage + 1d6 acid damage)",

    # Claws and talons
    "claw (1d4 slashing damage)",
    "claw (1d6 slashing damage)",
    "large claw (1d8 slashing damage)",
    "talon (1d6 slashing damage)",
    "razor claw (1d8 slashing damage; on critical hit, deal 1d6 additional slashing damage)",
    "claw (1d6 piercing damage; on hit, pull the target 5 ft while using your movement)",
    "talon (1d8 slashing damage)",
    "venomous claw (1d6 slashing damage + 1d4 poison damage)",
    "shadow claw (1d6 slashing damage + 1d6 necrotic damage)",
    "frost claw (1d6 slashing damage + 1d6 cold damage)",
    "flame claw (1d6 slashing damage + 1d6 fire damage)",

    # Horns, tusks and similar
    "horns (1d6 piercing damage)",
    "horns (2d6 piercing damage)",
    "tusks (1d8 piercing damage)",
    "gore (1d10 piercing damage; on hit, push the target 5 ft)",
    "horn (1d10 piercing damage; after moving 15 ft straight toward the target, deal 1d6 additional piercing damage on hit)",
    "antlers (1d8 piercing damage)",
    "spectral horn (1d8 piercing damage + 1d6 force damage)",

    # Tails
    "tail (1d6 bludgeoning damage)",
    "tail (1d8 bludgeoning damage)",
    "long tail (1d6 bludgeoning damage; reach 10 ft)",
    "hammered tail (1d6 bludgeoning damage; on hit, knock the target prone)",
    "spiked tail (1d8 piercing damage)",
    "spiked tail (1d10 piercing damage)",
    "venomous tail (1d6 piercing damage + 1d6 poison damage)",
    "barbed tail (1d8 piercing damage; on hit, deal 1d4 additional piercing damage if the creature moves away from you)",

    # Stingers
    "stinger (1d4 piercing damage)",
    "stinger (1d6 piercing damage + 1d4 poison damage)",
    "stinger (1d6 piercing damage + 1d6 poison damage, reach 10ft)",
    "paralyzing stinger (1d6 piercing damage; on hit, paralyze until the start of your next turn)",

    # Beaks and jaws
    "beak (1d6 piercing damage)",
    "beak (1d8 piercing damage)",
    "razor beak (1d8 piercing damage; on critical hit, deal 1d6 additional piercing damage)",

    # Tentacles and appendages
    "tentacle (1d6 bludgeoning damage)",
    "tentacle (1d8 bludgeoning damage)",
    "tentacle (1d6 bludgeoning damage; on hit, grapple the target)",
    "large tentacle (1d6 bludgeoning damage; on hit, grapple the target; if target is already grappled by the tentacle, at the start of your turn deal extra 1d6 bludgeoning damage)",

    # Hooves and headbutts
    "hoof (1d6 bludgeoning damage)",
    "hoof (1d8 bludgeoning damage)",
    "stomp (1d8 bludgeoning damage; reach 10 ft (shockwave); on hit, knock the target prone)",
    "ramming head (1d8 bludgeoning damage; on hit, push the target 5 ft)",
    "massive headbutt (1d10 bludgeoning damage; on hit, push the target 10 ft or knock them prone)",

    # Strange anatomical weapons
    "pseudopod (1d6 bludgeoning damage; on hit, reduce the target's speed to 0)",
    "razor tendril (1d6 slashing damage; on hit, drag around the target 5 ft using movement)",
    "bone blade (1d8 slashing damage)",
    "crystalline emitter (1d6 force damage; range 20/60; on hit, push the target 5 ft)"
    "sonic shriek (1d6 thunder damage; range 30/90)",
    "spit (1d4 bludgeoning damage; range 10/30)",
    "acid spit (1d4 bludgeoning damage + 1d6 acid damage; range 10/30)",
    "acid spray (1d6 acid damage; range 15/30)",
    "biological harpoon (1d6 piercing damage; range 20/60; on hit, pull the target 5 ft toward you)",
    "quill shot (1d6 piercing damage; range 20/60)",
    "web shot (1 bludgeoning damage; range 30/60; on hit, target's speed becomes 0)",
    "ink jet (1 bludgeoning damage; range 15/30; on hit, obscure the target's vision until the start of your next turn)",
    "mind-numbing spit (1d4 bludgeoning damage + 1d6 psychic damage; on hit, target has disadvantage on its next attack roll)"
]
board_games_list = [
    # D&D
    "dragonchess",
    "three-dragon ante",

    # Classic / traditional games
    "chess",
    "checkers",
    "backgammon",
    "go",
    "xiangqi",
    "shogi",
    "mahjong",
    "dominoes",
    "mancala",
    "nine men's morris",
    "reversi",
    "tic-tac-toe",

    # Card / tabletop games
    "playing cards",
    "dice game",
    "dice poker",
    "war",
    "blackjack",

    # Strategy / tavern-style games
    "carrom",
    "connect four",
    "battleship",
    "draughts",
]
cleric_spell_list = [
    # Cantrips
    # "guidance",
    # "light",
    # "mending",
    # "resistance",
    # "sacred flame",
    # "spare the dying",
    # "thaumaturgy",
    # "toll the dead",
    # "word of radiance",

    # 1st level
    "bane",
    "bless",
    "command",
    "create or destroy water",
    "cure wounds",
    "detect evil and good",
    "detect magic",
    "detect poison and disease",
    "guiding bolt",
    "healing word",
    "inflict wounds",
    "protection from evil and good",
    "purify food and drink",
    "sanctuary",
    "shield of faith",

    # 2nd level
    "aid",
    "augury",
    "blindness/deafness",
    "calm emotions",
    "continual flame",
    "enhance ability",
    "find traps",
    "gentle repose",
    "hold person",
    "lesser restoration",
    "locate object",
    "prayer of healing",
    "protection from poison",
    "silence",
    "spiritual weapon",
    "warding bond",
    "zone of truth",

    # 3rd level
    "animate dead",
    "aura of vitality",
    "beacon of hope",
    "bestow curse",
    "clairvoyance",
    "create food and water",
    "daylight",
    "dispel magic",
    "feign death",
    "glyph of warding",
    "magic circle",
    "mass healing word",
    "meld into stone",
    "protection from energy",
    "remove curse",
    "revivify",
    "sending",
    "speak with dead",
    "spirit guardians",
    "tongues",
    "water walk",

    # 4th level
    "aura of life",
    "aura of purity",
    "banishment",
    "control water",
    "death ward",
    "divination",
    "freedom of movement",
    "guardian of faith",
    "locate creature",
    "stone shape",

    # 5th level
    "commune",
    "contagion",
    "dispel evil and good",
    "flame strike",
    "geas",
    "greater restoration",
    "hallow",
    "insect plague",
    "legend lore",
    "mass cure wounds",
    "planar binding",
    "raise dead",
    "scrying",
    "summon celestial",

    # 6th level
    "blade barrier",
    "create undead",
    "find the path",
    "forbiddance",
    "harm",
    "heal",
    "heroes' feast",
    "planar ally",
    "sunbeam",
    "true seeing",
    "word of recall",

    # 7th level
    "conjure celestial",
    "divine word",
    "etherealness",
    "fire storm",
    "plane shift",
    "regenerate",
    "resurrection",
    "symbol",

    # 8th level
    "antimagic field",
    "control weather",
    "earthquake",
    "holy aura",
    "sunburst",

    # 9th level
    "astral projection",
    "gate",
    "mass heal",
    "true resurrection"
]
wizard_spell_list = [
    # Cantrips
    # "acid splash",
    # "chill touch",
    # "dancing lights",
    # "fire bolt",
    # "light",
    # "mage hand",
    # "mending",
    # "message",
    # "minor illusion",
    # "poison spray",
    # "prestidigitation",
    # "ray of frost",
    # "shocking grasp",
    # "thunderclap",
    # "true strike",

    # 1st level
    "alarm",
    "burning hands",
    "charm person",
    "color spray",
    "comprehend languages",
    "detect magic",
    "disguise self",
    "expeditious retreat",
    "false life",
    "feather fall",
    "find familiar",
    "fog cloud",
    "grease",
    "identify",
    "illusory script",
    "jump",
    "longstrider",
    "mage armor",
    "magic missile",
    "protection from evil and good",
    "shield",
    "silent image",
    "sleep",
    "thunderwave",
    "unseen servant",

    # 2nd level
    "alter self",
    "arcane lock",
    "augury",
    "blindness/deafness",
    "blur",
    "continual flame",
    "darkness",
    "darkvision",
    "detect thoughts",
    "enhance ability",
    "enlarge/reduce",
    "flaming sphere",
    "gentle repose",
    "gust of wind",
    "hold person",
    "invisibility",
    "knock",
    "levitate",
    "locate object",
    "magic mouth",
    "magic weapon",
    "mirror image",
    "misty step",
    "ray of enfeeblement",
    "rope trick",
    "scorching ray",
    "see invisibility",
    "shatter",
    "spider climb",
    "suggestion",
    "web",

    # 3rd level
    "animate dead",
    "bestow curse",
    "blink",
    "clairvoyance",
    "counterspell",
    "dispel magic",
    "fear",
    "fireball",
    "fly",
    "gaseous form",
    "glyph of warding",
    "haste",
    "hypnotic pattern",
    "lightning bolt",
    "magic circle",
    "major image",
    "nondetection",
    "phantom steed",
    "protection from energy",
    "remove curse",
    "sending",
    "sleet storm",
    "slow",
    "speak with dead",
    "stinking cloud",
    "tongues",
    "vampiric touch",
    "water breathing",

    # 4th level
    "arcane eye",
    "banishment",
    "blight",
    "confusion",
    "conjure minor elementals",
    "control water",
    "dimension door",
    "divination",
    "fabricate",
    "fire shield",
    "greater invisibility",
    "hallucinatory terrain",
    "ice storm",
    "locate creature",
    "phantasmal killer",
    "polymorph",
    "stone shape",
    "stoneskin",
    "wall of fire",

    # 5th level
    "animate objects",
    "cloudkill",
    "cone of cold",
    "conjure elemental",
    "contact other plane",
    "creation",
    "dominate person",
    "dream",
    "geas",
    "hold monster",
    "legend lore",
    "mislead",
    "modify memory",
    "passwall",
    "planar binding",
    "scrying",
    "seeming",
    "telekinesis",
    "teleportation circle",
    "wall of force",
    "wall of stone",

    # 6th level
    "chain lightning",
    "circle of death",
    "contingency",
    "create undead",
    "disintegrate",
    "eyebite",
    "flesh to stone",
    "globe of invulnerability",
    "guards and wards",
    "magic jar",
    "mass suggestion",
    "move earth",
    "programmed illusion",
    "sunbeam",
    "true seeing",
    "wall of ice",

    # 7th level
    "delayed blast fireball",
    "etherealness",
    "finger of death",
    "forcecage",
    "mirage arcane",
    "plane shift",
    "prismatic spray",
    "project image",
    "reverse gravity",
    "sequester",
    "simulacrum",
    "symbol",
    "teleport",

    # 8th level
    "antimagic field",
    "antipathy/sympathy",
    "clone",
    "control weather",
    "demiplane",
    "dominate monster",
    "incendiary cloud",
    "maze",
    "mind blank",
    "power word stun",
    "sunburst",

    # 9th level
    "astral projection",
    "foresight",
    "gate",
    "imprisonment",
    "meteor swarm",
    "power word kill",
    "prismatic wall",
    "shapechange",
    "time stop",
    "true polymorph",
    "weird",
    "wish"
]
improvised_weapon_list = [
    # Heavy / melee objects
    "crowbar (1d6 bludgeoning damage; versatile 1d8)",
    "pickaxe (1d8 piercing damage; two-handed)",
    "sledgehammer (1d10 bludgeoning damage; heavy, two-handed)",
    "shovel (1d6 bludgeoning damage; versatile 1d8)",
    "hoe (1d6 slashing damage; versatile 1d8)",
    "pitchfork (1d8 piercing damage; two-handed)",
    "iron shovel (1d8 bludgeoning damage; two-handed)",
    "blacksmith hammer (1d8 bludgeoning damage)",
    
    # Long / reach objects
    "staff (1d6 bludgeoning damage; versatile 1d8)",
    "iron pole (1d8 bludgeoning damage; reach)",
    "reinforced broom (1d6 bludgeoning damage; reach)",
    "walking cane (1d6 bludgeoning damage; light)",
    
    # Cutting / specialized objects
    "cleaver (1d6 slashing damage; light)",
    "butcher knife (1d6 piercing damage; light, thrown 20/60)",
    "meat hook (1d6 piercing damage; reach)",
    "scissors (1d6 piercing damage; light)",
    
    # Particularly strange but believable
    "iron frying pan (1d6 bludgeoning damage, thrown 15/40)",
    "cast-iron pot (1d8 bludgeoning damage; versatile 1d10)",
    "strange wooden piece (1d6 bludgeoning damage; two-handed)",
    "strange iron piece (1d8 bludgeoning damage; heavy, two-handed)",

    # Strange thrown objects
    "weighted brick (1d6 bludgeoning damage; thrown 20/60)",
    "iron horseshoe (1d6 bludgeoning damage; thrown 20/60)",
    "metal toolbox (1d8 bludgeoning damage; thrown 10/30; heavy)",
    "wooden mallet (1d6 bludgeoning damage; thrown 20/60)",
]
random_gadget = [
    # Mundane utility
    "pouch of marbles (20 marbles)",
    "ball bearings (20)",
    "chalk set",
    "folding ruler",
    "compact mirror",
    "magnifying lens",
    "small hourglass",
    "signal whistle",
    "mechanical timer",
    "lock picks",
    "grappling hook",
    "10 ft. silk cord",
    "collapsible cup",
    "waterproof container",
    "oil flask",
    "smoke pellet",
    "iron spikes (5)",
    "sealing wax kit",
    "small hand bell",
    "colored signal flags",

    # Practical adventuring gadgets
    "string alarm (30 ft. tripwire)",
    "spring-loaded snare",
    "hooded lantern shutter",
    "portable ink stamp",
    "wind-up compass",
    "folding caltrop strip",
    "miniature spyglass",
    "self-lighting matchbox",

    # Mechanical / magical gadgets
    "luminescent pendant (sheds dim light for 8 hours)",
    "arcane compass (points toward the nearest source of magic)",
    "whispering coins (transmits a short message to its paired coin)",
    "memory bead (records and reproduces a short sound)",
    "self-heating stone (keeps a small container warm)",
    "clockwork messenger beetle (travels a short distance and returns)",
    "magnetic retrieval disk (pulls small metallic objects toward itself)",
    "mechanical lock analyzer (indicates whether a lock is trapped)",
    "one-use barrier charm (briefly creates a hand-sized magical barrier)",
    "pocket fogger (releases a small cloud of harmless mist)",
]
warlock_spell_list = [
    # Cantrips
    # "blade ward",
    # "chill touch",
    # "eldritch blast",
    # "friends",
    # "mage hand",
    # "mind sliver",
    # "minor illusion",
    # "poison spray",
    # "prestidigitation",
    # "thunderclap",
    # "toll the dead",
    # "true strike",

    # 1st level
    "armor of agathys",
    "arms of hadar",
    "bane",
    "charm person",
    "comprehend languages",
    "detect magic",
    "expeditious retreat",
    "hellish rebuke",
    "hex",
    "illusory script",
    "protection from evil and good",
    "speak with animals",
    "tasha's hideous laughter",
    "unseen servant",
    "witch bolt",

    # 2nd level
    "cloud of daggers",
    "crown of madness",
    "darkness",
    "enthrall",
    "hold person",
    "invisibility",
    "mind spike",
    "mirror image",
    "misty step",
    "ray of enfeeblement",
    "spider climb",
    "suggestion",

    # 3rd level
    "counterspell",
    "dispel magic",
    "fear",
    "fly",
    "gaseous form",
    "hunger of hadar",
    "hypnotic pattern",
    "magic circle",
    "major image",
    "remove curse",
    "summon fey",
    "summon undead",
    "tongues",
    "vampiric touch",

    # 4th level
    "banishment",
    "blight",
    "charm monster",
    "dimension door",
    "hallucinatory terrain",
    "summon aberration",

    # 5th level
    "contact other plane",
    "dream",
    "hold monster",
    "jallarzi's storm of radiance",
    "mislead",
    "planar binding",
    "scrying",
    "synaptic static",
    "teleportation circle",

    # 6th level
    "arcane gate",
    "circle of death",
    "create undead",
    "eyebite",
    "summon fiend",
    "tasha's bubbling cauldron",
    "true seeing",

    # 7th level
    "etherealness",
    "finger of death",
    "forcecage",
    "plane shift",

    # 8th level
    "befuddlement",
    "demiplane",
    "dominate monster",
    "glibness",
    "power word stun",

    # 9th level
    "astral projection",
    "foresight",
    "gate",
    "imprisonment",
    "power word kill",
    "true polymorph",
    "weird"
]
warlock_cantrip_list = [
    "blade ward",
    "chill touch",
    "eldritch blast",
    "friends",
    "mage hand",
    "mind sliver",
    "minor illusion",
    "poison spray",
    "prestidigitation",
    "thunderclap",
    "toll the dead",
    "true strike"
]
random_magical_charms = [

    # ============================================================
    # DEFENSIVE
    # ============================================================

    "ironheart pendant (+1 AC while below half HP)",
    "warding charm (+1 AC against the first attack made against you each round)",
    "ember necklace (resistance to fire damage)",
    "frostbound ring (resistance to cold damage)",
    "stormglass pendant (resistance to lightning damage)",
    "venom ward (advantage on saving throws against poison)",
    "shadow veil (advantage on Dexterity (Stealth) checks made in dim light)",
    "guardian's eye (advantage on saving throws against being frightened)",
    "last breath charm (once per long rest, when reduced to 0 HP, drop to 1 HP instead)",
    "stoneheart ring (advantage on checks and saves against being moved against your will)",

    # ============================================================
    # MOVEMENT
    # ============================================================

    "windstep anklet (+5 ft walking speed)",
    "swiftstep charm (+10 ft walking speed while not wearing heavy armor)",
    "feather pendant (reduce falling damage by 20)",
    "spider's ring (advantage on checks made to climb)",
    "deepwater charm (gain a swimming speed equal to your walking speed)",
    "leaping charm (increase your jump distance by 50%)",
    "phantom anklet (once per short rest, ignore difficult terrain for 1 minute)",
    "hollow step ring (once per long rest, you can move through one creature's space without provoking opportunity attacks)",

    # ============================================================
    # SKILLS / EXPLORATION
    # ============================================================

    "scholar's monocle (advantage on Intelligence checks involving written information)",
    "hunter's fang (advantage on Wisdom (Survival) checks to track creatures)",
    "silver tongue pendant (advantage on one Charisma (Persuasion) check per short rest)",
    "watcher's eye (advantage on Wisdom (Perception) checks relying on sight)",
    "whispering charm (advantage on Wisdom (Perception) checks relying on hearing)",
    "lockpicker's ring (advantage on checks made to pick locks)",
    "traveler's compass (always know which direction is north and cannot become lost by nonmagical means)",
    "memory pendant (advantage on checks made to recall information you have previously encountered)",
    "dreamer's charm (you need 1 fewer hour of sleep to gain the benefits of a long rest)",
    "merchant's coin (you instinctively know whether a mundane object is worth significantly more or less than its asking price)",

    # ============================================================
    # COMBAT
    # ============================================================

    "berserker's charm (+1 damage while below half HP)",
    "hunter's mark pendant (+1 damage against a creature you have already hit this turn)",
    "duelist's ring (+1 AC while wielding a single one-handed weapon and no shield)",
    "warrior's tooth (+1 to initiative)",
    "executioner's charm (once per turn, as part of an attack action, deal +1d4 damage against a creature below half HP)",
    "bloodletter ring (when you score a critical hit, gain temporary HP equal to your proficiency bonus)",
    "predator's eye (advantage on the first attack roll you make against a creature that has not acted yet)",
    "counterstrike charm (when a creature misses you with a melee attack, you gain +1 to your next attack against it)",
    "thunderheart pendant (once per turn, when you move at least 10 ft before hitting with a melee attack, deal +1d4 thunder damage)",
    "last stand ring (+5 to attack rolls while you have 4 or fewer total HP and temporary HP)"

    # ============================================================
    # MAGIC
    # ============================================================

    "spellbinder's ring (+1 to spell attack rolls for one chosen spell)",
    "mana crystal pendant (once per long rest, regain a small amount of expended spellcasting material components)",
    "arcane focus charm (advantage on one concentration check per short rest)",
    "spellweaver's eye (you can sense whether a creature is currently concentrating on a spell)",
    "silent casting charm (once per short rest, cast a spell without verbal components)",
    "echo pendant (once per long rest, repeat the effect of a cantrip immediately after casting it)",
    "spellmirror ring (once per long rest, gain advantage on a saving throw against a spell)",
    "elemental charm (choose one damage type when the charm is created; once per turn, deal +1 damage of that type with a spell)",

    # ============================================================
    # INTERESTING / CONDITIONAL EFFECTS
    # ============================================================

    "thief's luck charm (once per long rest, reroll a failed Dexterity check)",
    "gambling coin (once per long rest, after rolling a d20, choose to reroll it; you must use the new result)",
    "mirror pendant (once per short rest, when a creature misses you, you can briefly create a visual duplicate of yourself until your next turn)",
    "moon charm (gain advantage on Wisdom and Dexterity checks made at night, but disadvantage on them during bright daylight)",
    "sun charm (gain advantage on saving throws against effects caused by undead)",
    "hunger charm (when you reduce a hostile creature to 0 HP, gain temporary HP equal to your proficiency bonus)",
    "dreamcatcher necklace (you cannot be magically put to sleep)",
    "echoing bell (once per long rest, repeat the last sentence spoken within 30 ft in the speaker's voice)",
    "truth pendant (the wearer knows when they personally speak a perfect truth, works on not seen events, but the truth must be precise)",
    "lucky rabbit charm (once per long rest, add 1d4 to a failed ability check after seeing the result)",
    "danger sense charm (the charm becomes warm when a hostile creature you cannot currently see is within 30 ft)",
    "grudge ring (choose one creature after it damages you; gain +1 to attack rolls against that creature until the end of your next turn)",
    "kindness charm (when you restore HP to another creature, you regain HP equal to your proficiency bonus)",
    "wanderer's pendant (you always know the approximate distance and direction of the place where you last slept)",
    "grave charm (advantage on death saving throws)",
    "nameless ring (creatures have difficulty remembering your appearance after you leave their presence)",
    "clockwork charm (once per long rest, add a 1d4 and your proficiency bonus to an initiative roll after seeing the result)",
    "mirror shard (once per long rest, when you fail a saving throw, you may roll again but must use the second result)",
    "void charm (once per long rest, when you would take damage from a spell, reduce that damage by 1d10)",
    "tiny crown (you gain advantage on one Charisma check against a creature that considers itself socially inferior to you)",
    "glass heart (+2 to Persuasion; -1 to saves against being frightened)"
]
enchanted_weapon_list = [

    # ============================================================
    # SWORDS
    # ============================================================

    "flame sword (+1 any sword; deals 1d6 additional fire damage on hit)",
    "frost sword (+1 any sword; deals 1d6 additional cold damage on hit)",
    "thunder sword (+1 any sword; deals 1d6 additional thunder damage on hit)",
    "venom sword (+1 any sword; deals 1d6 additional poison damage on hit)",
    "vampiric sword (+1 any sword; regain HP equal to 1d4 of the damage dealt once per turn)",
    "keen sword (+1 any sword; critical hit on a natural 19 or 20)",
    "executioner's sword (+2 any sword; deals 1d6 additional damage against creatures below half HP)",
    "duelist's sword (+1 any sword; gain +1 AC while wielding it and no other weapon)",
    "returning sword (+1 any sword; can be thrown and magically returns to your hand after the attack)",
    "phantom sword (+1 any sword; attacks can partially ignore nonmagical physical barriers)",

    # ============================================================
    # GREAT WEAPONS
    # ============================================================

    "flame greatsword (+1 weapon; deals 2d6 additional fire damage on hit)",
    "cleaving greatsword (+1 weapon; once per turn, excess damage can carry to an adjacent creature)",
    "executioner's greatsword (+2 weapon; deals 1d8 additional damage against creatures below half HP)",
    "heavy dagger (+2 weapon; deals 2d4 additional damage but loses the Light property)",
    "frost greataxe (+1 weapon; deals 1d6 additional cold damage on hit)",
    "thunder greataxe (+1 weapon; on a critical hit, the target is pushed 5 ft)",

    # ============================================================
    # DAGGERS / LIGHT WEAPONS
    # ============================================================

    "assassin's dagger (+1 weapon; deals 1d6 additional damage against creatures that have not acted yet)",
    "poisoned dagger (+1 weapon; deals 1d4 additional poison damage on hit)",
    "shadow dagger (+1 weapon; advantage on attacks while lightly obscured)",
    "returning dagger (+1 weapon; magically returns to your hand after being thrown)",
    "keen dagger (+1 weapon; critical hit on a natural 19 or 20)",
    "bleeding dagger (+1 weapon; on hit, target takes 1d4 damage at the start of its next turn)",
    "frost dagger (+1 weapon; deals 1d4 additional cold damage on hit)",

    # ============================================================
    # AXES / HAMMERS / BLUDGEONING
    # ============================================================

    "throwing handaxe (+1 weapon; returns to the wielder after being thrown)",
    "berserker's greataxe (+1 weapon; deals 1d6 additional damage while below half HP)",
    "keen battleaxe (+1 weapon; critical hit on a natural 19 or 20)",
    "flame battleaxe (+1 weapon; deals 1d6 additional fire damage on hit)",
    "thunder warhammer (+1 weapon; on hit, push the target 5 ft once per turn)",
    "crusher warhammer (+1 weapon; on a critical hit, knock the target prone)",
    "earth maul (+1 weapon; deals 1d6 additional bludgeoning damage and cannot be disarmed)",
    "returning hammer (+1 weapon; returns to the wielder after being thrown)",

    # ============================================================
    # POLEARMS
    # ============================================================

    "guardian spear (+1 weapon; gain +1 AC while wielding it)",
    "thunder spear (+1 weapon; on a critical hit, push the target 10 ft)",
    "flame spear (+1 weapon; deals 1d6 additional fire damage on hit)",
    "vicious halberd (+1 weapon; deals 1d6 additional damage on a critical hit)",
    "sentinel halberd (+1 weapon; creatures provoke opportunity attacks even when using Disengage)",
    "frost glaive (+1 weapon; deals 1d6 additional cold damage on hit)",

    # ============================================================
    # BOWS
    # ============================================================

    "flame bow (+1 any bow; arrows deal 1d6 additional fire damage on hit)",
    "frost bow (+1 any bow; arrows deal 1d6 additional cold damage on hit)",
    "thunder bow (+1 any bow; on a critical hit, the target is pushed 10 ft)",
    "keen bow (+1 any bow; critical hit on a natural 19 or 20)",
    "hunter's bow (+1 any bow; advantage on attacks against creatures you have tracked for at least 10 minutes)",
    "piercing bow (+2 any bow; attacks ignore nonmagical cover unless it's total)",
    "seeking bow (+1 any bow; once per turn, ignore disadvantage caused by distance or poor visibility)",

    # ============================================================
    # CROSSBOWS
    # ============================================================

    "flame crossbow (+1 any crossbow; bolts deal 1d6 additional fire damage on hit)",
    "frost crossbow (+1 any crossbow; bolts deal 1d6 additional cold damage on hit)",
    "piercing crossbow (+2 any crossbow; attacks ignore half cover and arrows can pierce and hit the enemy behind if in trajectory, dealing hald the damage on hit)",
    "repeating crossbow (+1 any crossbow; ignores the Loading property)",
    "seeking crossbow (+1 any crossbow; once per turn, ignore disadvantage from long range)",
    "assassin's crossbow (+1 any crossbow; deals 1d6 additional damage against creatures that have not acted yet)",

    # ============================================================
    # SPECIAL / FAMOUS WEAPON TYPES
    # ============================================================

    "silvered sword (+1 any sword; attacks count as silvered and deal 1d4 additional radiant damage to undead)",
    "sunblade (+2 longsword; deals 1d8 additional radiant damage to undead and fiends)",
    "lifestealing sword (+2 any sword; on a critical hit, regain 2d6 HP)",
    "bane weapon (+1 weapon; choose one creature type; deals 1d6 additional damage against that type)",
    "disarming weapon (+1 weapon; on a critical hit, target must succeed on a Strength save or drop one held item)",
    "crippling weapon (+1 weapon; on a critical hit, target's speed is reduced by 10 ft until the end of its next turn)",
    "wounding weapon (+1 weapon; critical hits inflict a bleeding wound dealing 1d4 damage at the start of the target's next turn)",
    "arcane weapon (+1 weapon; can be used as a spellcasting focus)",
    "spellbreaker weapon (+1 weapon; deals 1d6 additional force damage to creatures concentrating on a spell)",
    "soulbound weapon (+1 weapon; cannot be willingly dropped or disarmed while its wielder is conscious)",

    # ============================================================
    # HIGHER-POWER ENCHANTMENTS
    # ============================================================

    "masterwork sword (+2 any sword; deals 1d4 additional damage on every hit)",
    "masterwork bow (+2 any bow; attacks ignore half cover)",
    "masterwork crossbow (+2 any crosbow; attacks ignore half cover)",
    "masterwork axe (+2 any axe; critical hits deal one additional weapon die)",
    "masterwork spear (+2 any spear; opportunity attacks made with it have advantage)",

    "greater flame sword (+3 any sword; deals 1d6 additional fire damage on hit)",
    "greater frost sword (+3 any sword; deals 1d6 additional cold damage on hit)",
    "greater thunder hammer (+3 any hammer; deals 1d6 additional thunder damage and pushes the target 5 ft on hit)",
    "greater keen weapon (+3 weapon; critical hit on a natural 19 or 20)",
]
sentient_item_list = [

    # ============================================================
    # CLASSIC SENTIENT WEAPONS
    # ============================================================

    "sentient sword (can communicate telepathically; has its own personality and preferences)",
    "sentient greatsword (can communicate telepathically; seeks worthy opponents)",
    "sentient dagger (speaks aloud; enjoys manipulation and deception)",
    "sentient axe (speaks aloud; constantly urges its wielder toward violence)",
    "sentient bow (communicates telepathically; refuses to shoot at targets it considers innocent)",
    "sentient spear (can communicate telepathically; values discipline and honor)",

    "possessive weapon (sentient weapon that becomes jealous when its wielder uses another weapon)",
    "cowardly weapon (sentient weapon that attempts to avoid dangerous fights)",
    "bloodthirsty weapon (sentient weapon that demands combat and grows excited when it draws blood)",
    "protective weapon (sentient weapon that attempts to defend its wielder from danger)",
    "treacherous weapon (sentient weapon that occasionally attempts to sabotage its wielder)",

    # ============================================================
    # CLASSIC D&D-STYLE SENTIENT ITEMS
    # ============================================================

    "sentient magic item (communicates telepathically and can refuse to activate its abilities)",
    "sentient shield (can communicate telepathically; automatically warns its wielder of danger)",
    "sentient armor (can communicate telepathically; has its own opinions about how its wearer behaves)",
    "sentient spellbook (can communicate telepathically; refuses to reveal some of its spells)",
    "sentient wand (speaks aloud; has its own preferences regarding which spells are cast)",
    "sentient staff (communicates telepathically; possesses knowledge unknown to its wielder)",
    "sentient ring (communicates telepathically; attempts to influence its wearer's decisions)",
    "sentient amulet (can communicate telepathically; senses nearby magical creatures)",

    # ============================================================
    # LIVING / ORGANIC ITEMS
    # ============================================================

    "living cloak (breathes and moves slightly on its own; can communicate through gestures)",
    "living backpack (has a small mouth and can complain about what is placed inside it)",
    "living boots (can move their feet independently and refuse to walk toward danger)",
    "living gloves (can move independently and occasionally interact with nearby objects)",
    "living rope (can move like a small snake and obey simple commands)",
    "living belt (tightens or loosens itself and can communicate through movement)",
    "living hat (can move its brim and communicates through exaggerated gestures)",
    "living lantern (has a personality and can control the intensity of its own light)",
    "living mirror (can communicate through images reflected on its surface)",
    "living key (can move toward the lock it belongs to and refuses to open certain doors)",

    # ============================================================
    # CREATURE-LIKE OBJECTS
    # ============================================================

    "mimic trinket (small object capable of disguising itself as another mundane object)",
    "living coin (moves by itself and attempts to return to its owner)",
    "living dice (rolls itself and appears to possess a personality)",
    "living marble (moves unpredictably and reacts to nearby creatures)",
    "living music box (plays itself and changes its melody according to its mood)",
    "living book (can turn its own pages and communicate through written words)",
    "living painting (can move inside its own frame and interact with its depicted environment)",
    "living doll (small animated creature that can communicate and perform simple tasks)",
    "living toy soldier (tiny animated construct that obeys simple commands)",
    "living chess piece (can move independently and communicates with other pieces)",

    # ============================================================
    # MAGICAL / STRANGE SENTIENT OBJECTS
    # ============================================================

    "whispering orb (floating orb that speaks constantly and knows fragments of forgotten information)",
    "hungry pouch (sentient pouch that demands particular objects as food)",
    "memory crystal (stores memories and can communicate them to whoever touches it)",
    "dream catcher (sentient magical object that absorbs dreams and can replay them)",
    "fortune coin (speaks cryptic predictions when flipped)",
    "compass of opinions (sentient compass that gives unsolicited advice instead of simply pointing north)",
    "argumentative teapot (brews itself and constantly argues with anyone nearby)",
    "jealous necklace (becomes hostile toward other magical jewelry)",
    "curious magnifying glass (moves toward anything it finds interesting and reveals hidden details)",
    "wandering candle (a candle that floats around its owner and refuses to extinguish itself)",

    # ============================================================
    # PARASITIC / LIVING MAGIC ITEMS
    # ============================================================

    "symbiotic weapon (living weapon that forms a bond with its wielder and grows alongside them)",
    "parasitic armor (living armor that feeds on its wearer's vitality)",
    "symbiotic cloak (living cloak that protects its wearer instinctively)",
    "living gauntlet (organic gauntlet that attaches itself to its wielder)",
    "sentient familiar trinket (small magical object capable of scouting independently)",
]
random_drug_list = [
    # Mild / socially common
    "tobacco (mild stimulant; dependence-forming)",
    "khat (stimulant; increases alertness but causes restlessness)",
    "opium (strong sedative and painkiller; highly addictive)",
    "cannabis (mild intoxicant; alters perception and coordination)",

    # Recreational / potent
    "cocaine (powerful stimulant; causes heightened energy and confidence)",
    "amphetamine (strong stimulant; suppresses fatigue and appetite)",
    "MDMA (euphoric stimulant; heightens sociability and emotional intensity)",
    "LSD (powerful hallucinogen; dramatically alters perception)",

    # Severe / dangerous
    "heroin (powerful opioid; intense euphoria and sedation; highly addictive)",
    "methamphetamine (extremely potent stimulant; severe dependence potential)",
    "fentanyl (extremely potent opioid; dangerous overdose risk)",
    "crack cocaine (rapid-acting stimulant; highly addictive)",

    # D&D / fantasy substances
    "dreamlily (Eberron narcotic; induces euphoria and dreamlike relaxation)",
    "shiver (Eberron narcotic; produces intense euphoria and heightened sensation)",
    "zzar (strong intoxicating beverage; causes drunkenness and impaired judgment)",
]
random_luxury_item = [
    "fine clothing",
    "silk scarf",
    "ornamental cloak",
    "silver hairpin",
    "golden brooch",
    "decorative ring",
    "perfume vial",
    "fine shaving kit",
    "silver grooming set",
    "ornamental mirror",
    "fine pocket watch",
    "decorated walking cane",
    "ivory comb",
    "engraved flask",
    "silver drinking cup",
    "fine wine bottle",
    "jewelry box",
    "small jewelry collection",
    "ornamental snuffbox",
    "gold-plated cutlery",
    "fine writing set",
    "ornamental inkpot",
    "quality parchment",
    "personal seal",
    "engraved signet ring",
    "calling-card case",
    "fine musical instrument",
    "decorative statuette",
    "small painting",
    "expensive book",
    "rare book",
    "collection of curiosities",
    "silk handkerchief",
    "embroidered gloves",
    "fine leather gloves",
    "luxury travel case",
    "decorated lantern",
    "ornamental key",
    "small gemstone",
    "commemorative medal",
]
apostle_divine_spell_list = [
    # Sin / destructive manifestations
    "bane (free at will)",
    "command (1/long rest)",
    "inflict wounds (3/long rest; cast at level 2)",
    "hellish rebuke (free at will)",
    "dissonant whispers (2/long rest)",
    "ray of sickness (free at will)",

    # Virtue / protective manifestations
    "bless (free at will)",
    "healing word (3/long rest)",
    "sanctuary (1/long rest)",
    "heroism (1/long rest)",
    "protection from evil and good (1/long rest)",

    # More mysterious divine manifestations
    "detect evil and good (free at will)",
    "detect magic (free at will)",

    # Stronger manifestations
    "guiding bolt (1/short rest)",
    "lesser restoration (1/long rest)",
    "darkness (1/long rest)",
    "hold person (1/long rest; cast at level 3)",
    "spiritual weapon (1/short rest; cast at level 4)",
    "misty step (3/short rest)",
    "divine smite (cast at level 3; 1/short rest)"
]
random_apostle_weapon = [
    
    "Halberd of Foresight (+3 halberd)", # justice
    "The Safe Blade (+3 longsword)", # prudence
    "The Even Edge (+3 rapier)", # temperance
    "Spear of the Unfaltering (+3 spear)", # courage
    "The Beacon (+3 AC charm)", # faith
    "Dawn's Promise (+3 shortbow)", # hope
    "The Giver's Hand (+3 kinetic gauntlet)", # charity

    
    "Crown of the Unbowed (+3 longbow)", # pride
    "The Gilded Hand (+3 trident)", # greed
    "Heartseeker (+3 musket)", # lust
    "The Borrowed Edge (+3 dagger)", # envy
    "The Devouring Maw (+3 scythe)", # gluttony
    "Bloodwaker (+3 battleaxe)", # wrath
    "The Sleeper's Doom (+3 spiked ball-and-chains)" # sloth
]
random_dice_list = [4, 6, 6, 8, 8, 10, 12] # (ex: d4, d6, d8, d10, d12, d20) some dice are more common than others, so they appear multiple times in the list to increase their probability of being rolled. The d20 is not included because it is not used for normal hp pools.


# "overall_cr": {"apply": "add", "expr": [{"const": 0.5}]}


wealth = {
    Wealth.OPULENT: {
        "other_info": {
            "coins": {
                "apply": "add",
                "expr": [
                    {"const": 6.00},
                    {"rd_choice": [2.00, 4.00, 6.00, 8.00, 24.00]}
                ]
            },

            "equipment": {
                "apply": "add",
                "expr": [
                    {"rd_choice": random_luxury_item},
                    {"rd_choice": random_luxury_item},
                    {"rd_choice": [{"rd_choice": random_luxury_item}, []]},
                    {"rd_choice": random_gadget},
                    {"rd_choice": random_gadget},
                    {"rd_choice": enchanted_weapon_list},
                    {"rd_choice": [{"rd_choice": enchanted_weapon_list}, []]}
                ]
            },

            "overall_cr": {"apply": "add", "expr": [{"const": 0.5}]}
        }
    },

    Wealth.RICH: {
        "other_info": {
            "coins": {
                "apply": "add",
                "expr": [
                    {"const": 3.00},
                    {"rd_choice": [1.00, 2.00, 3.00, 4.00, 12.00]}
                ]
            },

            "equipment": {
                "apply": "add",
                "expr": [
                    {"rd_choice": random_luxury_item},
                    {"rd_choice": random_gadget},
                    {"rd_choice": random_gadget},
                    {"rd_choice": [{"rd_choice": enchanted_weapon_list}, []]}
                ]
            },

            "overall_cr": {"apply": "add", "expr": [{"const": 0.25}]}
        }
    },

    Wealth.WEALTHY: {
        "other_info": {
            "coins": {
                "apply": "add",
                "expr": [
                    {"const": 0.90},
                    {"rd_choice": [0.30, 0.60, 0.90, 1.20, 3.60]}
                ]
            },

            "equipment": {
                "apply": "add",
                "expr": [
                    {"rd_choice": random_luxury_item},
                    {"rd_choice": random_gadget},
                    {"rd_choice": [
                        [],
                        {"rd_choice": [{"rd_choice": enchanted_weapon_list}, [], []]},
                        {"rd_choice": random_luxury_item},
                        {"rd_choice": random_gadget}
                    ]}
                ]
            },

            "overall_cr": {"apply": "add", "expr": [{"const": 0.0625}]}
        }
    },

    Wealth.MODEST: {
        "other_info": {
            "coins": {
                "apply": "add",
                "expr": [
                    {"const": 0.30},
                    {"rd_choice": [0.10, 0.20, 0.30, 0.40, 1.20]}
                ]
            },

            "equipment": {
                "apply": "add",
                "expr": [
                    {"rd_choice": [
                        [],
                        [],
                        [],
                        {"rd_choice": random_gadget},
                        {"rd_choice": random_luxury_item}
                    ]},
                    {"rd_choice": [
                        [],
                        [],
                        [],
                        {"rd_choice": random_gadget},
                        {"rd_choice": [{"rd_choice": enchanted_weapon_list}, [], [], [], [], []]}
                    ]}
                ]
            },

            "overall_cr": {"apply": "add", "expr": [{"const": 0.03125}]}
        }
    },

    Wealth.POOR: {
        "other_info": {
            "coins": {
                "apply": "add",
                "expr": [
                    {"const": 0.03},
                    {"rd_choice": [0.01, 0.02, 0.03, 0.04, 0.12]}
                ]
            },

            "equipment": {
                "apply": "add",
                "expr": [
                    {"rd_choice": [
                        [],
                        [],
                        [],
                        [],
                        {"rd_choice": random_gadget}
                    ]}
                ]
            }
        }
    }
}

base = { # This one is used to define the base dependecy of some stats, like proficiency bonus, ability_mod, or others
    # Formula: proficiency_bonus = 2 + ((level - 1) / 4)
    "proficiency_bonus": { 
    "apply": "replace",
    "expr": [
        {"add": [
            {"const": 2},
            {"divide": [
                {"add": [
                    {"stat": "level"},
                    {"const": -1}
                ]},
                {"const": 4}
            ]}
        ]}
    ]
},

    # Formula: ability_mod = (ability_score - 10) / 2
    "strength_mod": {
    "apply": "replace",
    "expr": [
        {"divide": [
            {"add": [
                {"stat": "strength"},
                {"const": -10}
            ]},
            {"const": 2}
        ]}
    ]
},
    "dexterity_mod": {
    "apply": "replace",
    "expr": [
        {"divide": [
            {"add": [
                {"stat": "dexterity"},
                {"const": -10}
            ]},
            {"const": 2}
        ]}
    ]
},
    "constitution_mod": {
    "apply": "replace",
    "expr": [
        {"divide": [
            {"add": [
                {"stat": "constitution"},
                {"const": -10}
            ]},
            {"const": 2}
        ]}
    ]
},
    "intelligence_mod": {
    "apply": "replace",
    "expr": [
        {"divide": [
            {"add": [
                {"stat": "intelligence"},
                {"const": -10}
            ]},
            {"const": 2}
        ]}
    ]
},
    "wisdom_mod": {
    "apply": "replace",
    "expr": [
        {"divide": [
            {"add": [
                {"stat": "wisdom"},
                {"const": -10}
            ]},
            {"const": 2}
        ]}
    ]
},
    "charisma_mod": {
    "apply": "replace",
    "expr": [
        {"divide": [
            {"add": [
                {"stat": "charisma"},
                {"const": -10}
            ]},
            {"const": 2}
        ]}
    ]
},

    # Formula: initiative = dexterity_mod
    "initiative": {"apply": "replace", "expr": [{"stat": "dexterity_mod"}]},

    # Formula: hp_dice = random_dice
    "hp_dice": {"apply": "replace", "expr": [{"rd_choice": random_dice_list}]},

    # Formula: hp = random_dice + constitution_mod + ((random_dice/2 + 0.5 + constitution_mod) * (level - 1))
    "hp": {"apply": "replace", "expr": [{"add": [{"stat": "hp_dice"}, {"stat": "constitution_mod"}, {"multiply": [{"add": [{"divide": [{"stat": "hp_dice"}, {"const": 2}]}, {"const": 0.5}, {"stat": "constitution_mod"}]}, {"add": [{"stat": "level"}, {"const": -1}]}]}]}]},

    # Formula: passive_perception = 10 + wisdom_mod
    "passive_perception": {"apply": "replace", "expr": [{"add": [{"const": 10}, {"stat": "wisdom_mod"}]}]},

    "spellcasting_ability_mod": {
    "apply": "replace",
    "expr": [
        {"divide": [
            {"add": [
                {"stat": {"stat": "spellcasting_ability"}},
                {"const": -10}
            ]},
            {"const": 2}
        ]}
    ]
},

    # Formula: spell_attack_bonus = spellcasting_ability_mod + proficiency_bonus
    "spell_attack_bonus": {"apply": "replace", "expr": [{"add": [{"divide": [{"stat": "spellcasting_ability_mod"}, {"const": 2}]}, {"stat": "proficiency_bonus"}]}]},

    # Formula: spell_save_dc = 8 + spellcasting_ability_mod + proficiency_bonus
    "spell_save_dc": {"apply": "replace", "expr": [{"add": [{"const": 8}, {"stat": "spellcasting_ability_mod"}, {"stat": "proficiency_bonus"}]}]}
}

race = { # Common elf contains what a race can modify, being some sort of template
    "Common Elf": {
        "core_combat": {
            "hp": {"apply": "add", "expr": [{"const": 0}]},
            "hp_dice": {"apply": "add", "expr": [{"const": 0}]},
            "ac": {"apply": "add", "expr": [{"const": 0}]},
            "initiative": {"apply": "add", "expr": [{"const": 0}]},
            "speed_bonus": {"speed.walking": {"apply": "add", "expr": [{"const": 0}]}}, #it's going to be added to the base speed (speed.walking is 30ft others are 0) of the specified type
            "size": {"apply": "replace", "expr": [{"const": Size.MEDIUM}]} #basic is medium
        },
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 0}]},
            "dexterity": {"apply": "add", "expr": [{"const": 2}]},
            "constitution": {"apply": "add", "expr": [{"const": 0}]},
            "intelligence": {"apply": "add", "expr": [{"const": 1}]},
            "wisdom": {"apply": "add", "expr": [{"const": 0}]},
            "charisma": {"apply": "add", "expr": [{"const": 0}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["longsword","shortsword","longbow","shortbow"]}]},
            "armors": {"apply": "replace", "expr": [{"max": [{"const": ArmorType.UNARMORED}, {"stat": "armors"}]}]},
            "tools": {"apply": "add", "expr": [{"const": []}]},
            "skills": {"apply": "add", "expr": [{"const": ["perception"]}]},
            "saving_throws": {"apply": "add", "expr": [{"const": []}]}
        },
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "spellcasting_ability": {"apply": "replace", "expr": [{"rd_choice": ["wisdom", "intelligence", "charisma"]}]},
            "spell_slots": {"spell_slots.1": {"apply": "add", "expr": [{"const": 0}]},
                            "spell_slots.2": {"apply": "add", "expr": [{"const": 0}]}},
            "known_spells": {"apply": "add", "expr": [{"const": []}]},
            "known_cantrips": {"apply": "add", "expr": [{"rd_choice": wizard_cantrip_list}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": []}]},
            "immunities": {"apply": "add", "expr": [{"const": "charmed (magic-induced sleep)"}]},
            "vulnerabilities": {"apply": "add", "expr": [{"const": []}]},
            "add_advantage_on": {"apply": "add", "expr": [{"const": []}]},
            "add_disadvantage_on": {"apply": "add", "expr": [{"const": []}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": ("darkvision", 60, "ft")}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.0625}]}
        }
    },
    "Polar Human": {
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 1}]},
            "constitution": {"apply": "add", "expr": [{"const": 1}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]},
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["shortsword","spear","harpoon","shortbow"]}]},
            "armors": {"apply": "replace", "expr": [{"max": [{"const": ArmorType.LIGHT}, {"stat": "armors"}]}]},
            "tools": {"apply": "add", "expr": [{"const": ["ice fishing tools"]}]},
            "skills": {"apply": "add", "expr": [{"const": ["survival","athletics"]}]},
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": "cold"}]}
        }
    },
    "Quarryan Human": {
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 1}]},
            "intelligence": {"apply": "add", "expr": [{"const": 1}]},
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["shortsword","light crossbow","flintlock pistol","spear"]}]},
            "tools": {"apply": "add", "expr": [{"const": ["navigation tools"]}]},
            "skills": {"apply": "add", "expr": [{"const": ["deception","persuasion"]}]},
        }
    },
    "South Herian Human": {
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 1}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]},
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["longsword","shortsword","longbow","shortbow","rapier"]}]},
            "armors": {"apply": "replace", "expr": [{"max": [{"const": ArmorType.LIGHT}, {"stat": "armors"}]}]},
            "skills": {"apply": "add", "expr": [{"const": ["persuasion","insight"]}]},
        }
    },
    "North Herian Human": {
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 1}]},
            "constitution": {"apply": "add", "expr": [{"const": 1}]},
            "intelligence": {"apply": "add", "expr": [{"const": 1}]},
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["longsword","shortsword","light crossbow","shortbow","hand crossbow"]}]},
            "tools": {"apply": "add", "expr": [{"const": "mason's tools"}]},
            "skills": {"apply": "add", "expr": [{"const": "history"}]}
        }
    },
    "Plains Dorojan Human": {
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 1}]},
            "constitution": {"apply": "add", "expr": [{"const": 1}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["longsword","shortsword","longbow","shortbow"]}]},
            "skills": {"apply": "add", "expr": [{"const": ["animal handling","survival"]}]}
        }
    },
    "Mountains Dorojan Human": {
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 1}]},
            "constitution": {"apply": "add", "expr": [{"const": 1}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["shortsword","shortbow"]}]},
            "skills": {"apply": "add", "expr": [{"const": ["athletics","acrobatics"]}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": "cold"}]}
        }
    },
    "Half-Elf": {
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 1}]},
            "dexterity": {"apply": "add", "expr": [{"const": 1}]},
            "charisma": {"apply": "add", "expr": [{"const": 2}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"rd_choice": martial_weapon_list}, {"rd_choice": martial_weapon_list}]},
            "armors": {"apply": "replace", "expr": [{"max": [{"const": ArmorType.LIGHT}, {"stat": "armors"}]}]},
            "skills": {"apply": "add", "expr": [{"const": ["perception", "random_skill_list"]}]}
        },
        "other_info": {
            "immunities": {"apply": "add", "expr": [{"const": ["charmed (magic-induced sleep)"]}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": ("darkvision", 60, "ft")}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.0625}]}
        }
    },
    "Plasmoid": {
        "ability_scores": {
            "constitution": {"apply": "add", "expr": [{"const": 2}]},
            "intelligence": {"apply": "add", "expr": [{"const": 1}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": "acid"}]},
            "immunities": {"apply": "add", "expr": [{"const": "poisoned"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": [
                ("darkvision", 60, "ft"), ("hold breath", 15, "minutes"),
                "amorphous form (can squeeze through 1-inch gaps)",
                "fatural pseudopods (can manipulate objects without hands)"]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.0625}]}
        }
    },
    "Spirit": {
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": -1}]},
            "dexterity": {"apply": "add", "expr": [{"const": 1}]},
            "wisdom": {"apply": "add", "expr": [{"const": 2}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["scyter","dagger","quarterstaff"]}]},
            "skills": {"apply": "add", "expr": [{"const": ["insight","perception"]}]},
            "saving_throws": {"apply": "add", "expr": [{"const": "wisdom"}]}
        },
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "spellcasting_ability": {"apply": "add", "expr": [{"const": "wisdom"}]},
            "known_cantrips": {"apply": "add", "expr": [{"rd_choice": druid_cantrip_list}]}
        },

        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": "necrotic"}]},
            "vulnerabilities": {"apply": "add", "expr": [{"const": "radiant"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": [
                ("darkvision", 60, "ft"),
                ("hold breath", 10, "minutes"),
                "incorporeal movement (can move through creatures and objcts as if they're difficult terrain)",
                ("true sight", 15, "ft"),
                ("spectral sense (sense living creatures)", 60, "ft")
            ]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.5}]}
        }
    },
    "Lopunnie": {
        "core_combat": {
            "initiative": {"apply": "add", "expr": [{"const": 5}]},
            "speed_bonus": {"speed.walking": 
                                {"apply": "add", "expr": [{"const": 5}]}
                            }, #it's going to be added to the base speed (speed.walking is 30ft others are 0) of the specified type
        },
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 2}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"rd_choice": simple_weapon_list}, {"rd_choice": simple_weapon_list}]},
            "skills": {"apply": "add", "expr": [{"const": "acrobatics"}]}
        },
        "other_info": {
            "other_physical_features": {"apply": "add", "expr": [{"const": [
                ("darkvision", 60, "ft"),
                "keen hearing",
                "keen smell"]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.125}]}
        }
    },
    "Common Birdling": {
        "core_combat": {
            "speed_bonus": {"speed.walking": {"apply": "add", "expr": [{"const": 5}]},
                            "speed.flying": {"apply": "replace", "expr": [{"const": 30}]}}
        },
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": -1}]},
            "dexterity": {"apply": "add", "expr": [{"const": 2}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"rd_choice": simple_weapon_list}, {"rd_choice": simple_weapon_list}]},
            "armors": {"apply": "replace", "expr": [{"max": [{"const": ArmorType.LIGHT}, {"stat": "armors"}]}]},
            "skills": {"apply": "add", "expr": [{"const": "perception"}]}
        },
        "other_info": {
            "other_physical_features": {"apply": "add", "expr": [{"const": "keen sight"}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.5}]}
        }
    },
    "Hybrid": {
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 1}]},
            "dexterity": {"apply": "add", "expr": [{"const": 1}]},
            "constitution": {"apply": "add", "expr": [{"const": 1}]},
            "intelligence": {"apply": "add", "expr": [{"const": 1}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]},
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"rd_choice": random_skill_list}, {"rd_choice": random_skill_list}]}
        },
        "other_info": {
            "other_physical_features": {"apply": "add", "expr": [{"const": 
                "adaptive physiology (once per long rest, gain advantage on one saving throw of choice for the day)"}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.0625}]}
            
        }
    },
    "Other": {
        "ability_scores": {
            "constitution": {"apply": "add", "expr": [{"const": 1}]},
            "intelligence": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"rd_choice": random_weapon_list}]},
            "skills": {"apply": "add", "expr": [{"rd_choice": random_skill_list}, {"rd_choice": random_skill_list}]},
            "tools": {"apply": "add", "expr": [{"rd_choice": random_toolkit_list}]},
            "armors": {"apply": "replace", "expr": [{"max": [{"rd_choice": [ArmorType.UNARMORED, ArmorType.LIGHT, ArmorType.MEDIUM, ArmorType.HEAVY]}, {"stat": "armors"}]}]},
            "saving_throws": {"apply": "add", "expr": [{"rd_choice": ["dexterity", "strenght", "constitution", "wisdom", "charisma", "intelligence"]}]}
        },
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"max": [{"rd_choice": [MagicSource.INNATE, MagicSource.NONE]}, {"stat": "magic_source"}]}]},
            "spellcasting_ability": {"apply": "replace", "expr": [{"rd_choice": ["wisdom", "intelligence", "charisma"]}]},
            "spell_slots": {"spell_slots.1": {"apply": "add", "expr": [{"rd_choice": [0, 0, 0, 1, 1, 2]}]},
                            "spell_slots.2": {"apply": "add", "expr": [{"rd_choice": [0, 0, 1]}]}},
            "known_spells": {"apply": "add", "expr": [{"rd_choice": first_level_spell}]},
            "known_cantrips": {"apply": "add", "expr": [{"rd_choice": [{"add": [wizard_cantrip_list, druid_cantrip_list, cleric_cantrip_list]}]}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"rd_choice": random_damage_type_list}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.25}]}
        }
    },
    "Dark Elf": {
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 2}]},
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"rd_choice": martial_weapon_list}, {"rd_choice": simple_weapon_list}]},
            "skills": {"apply": "add", "expr": [{"const": "perception"}]}
        },
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "known_spells": {"apply": "add", "expr": [{"const": ["Dancing Lights (free 1/day)", "Faerie Fire (free 1/day)", "Darkness (free 1/day)"]}]}
        },
        "other_info": {
            "immunities": {"apply": "add", "expr": [{"const": "charmed (magic-induced sleep)"}]},
            "vulnerabilities": {"apply": "add", "expr": [{"const": "sunlight sensitivity"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": ("darkvision", 120, "ft")}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.0625}]}
        }
    },
    "Wood Elf": {
        "core_combat": {
            "speed_bonus": {"speed.walking": {"apply": "add", "expr": [{"const": 5}]}}
        },
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 2}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"rd_choice": martial_weapon_list}, {"rd_choice": simple_weapon_list}]},
            "skills": {"apply": "add", "expr": [{"const": "perception"}]}
        },
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "known_cantrips": {"apply": "add", "expr": [{"rd_choice": wizard_cantrip_list}, {"const": "Mask of the Wild"}]}
        },
        "other_info": {
            "immunities": {"apply": "add", "expr": [{"const": "charmed (magic-induced sleep)"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": ("darkvision", 60, "ft")}]},
        }
    },
    "Deep Elf": {
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 2}]},
            "constitution": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["light crossbow","spiked ball and chain"]}]},
            "skills": {"apply": "add", "expr": [{"const": "perception"}]}
        },
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "known_cantrips": {"apply": "add", "expr": [{"rd_choice": wizard_cantrip_list}]}
        },
        "other_info": {
            "immunities": {"apply": "add", "expr": [{"const": "charmed (magic-induced sleep)"}]},
            "add_disadvantage_on": {"apply": "add", "expr": [{"const": "perception(sight) checks done in direct sunlight"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": ("darkvision", 120, "ft")}]},
        }
    },
    "Moonskin Elf": {
        "core_combat": {
            "speed_bonus": {"speed.walking": {"apply": "add", "expr": [{"const": 5}]}}, #it's going to be added to the base speed (speed.walking is 30ft others are 0) of the specified type
        },
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 1}]},
            "intelligence": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["spear","javelin","longbow","shortbow"]}]},
            "skills": {"apply": "add", "expr": [{"const": "perception"}]}
        },
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "known_cantrips": {"apply": "add", "expr": [{"rd_choice": druid_cantrip_list}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": "suffocation (it makes you drop to half your hp first, then to 0 hp as normal)"}]},
            "immunities": {"apply": "add", "expr": [{"const": "charmed (magic-induced sleep)"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": ("darkvision", 60, "ft")}, {"const": ("hold breath", 10, "minutes")}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.0625}]}
        }
    },
    "Pixie": {
        "core_combat": {
            "hp_dice": {"apply": "subtract", "expr": [{"const": 2}]},
            "speed_bonus": {"speed.flying": {"apply": "replace", "expr": [{"const": 30}]}},
            "size": {"apply": "replace", "expr": [{"const": Size.TINY}]} #basic is medium
        },
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": -4}]},
            "dexterity": {"apply": "add", "expr": [{"const": 3}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]},
            "charisma": {"apply": "add", "expr": [{"const": 2}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["shortsword", "shortbow"]}]},
            "skills": {"apply": "add", "expr": [{"const": ["perception", "stealth"]}]}
        },
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "spellcasting_ability": {"apply": "replace", "expr": [{"const": "charisma"}]},
            "known_spells": {"apply": "add", "expr": [{"const": "invisibility (free 1/day)"}]},
            "known_cantrips": {"apply": "add", "expr": [{"const": "druidcraft"}]}
        },
        "other_info": {
            "overall_cr": {"apply": "add", "expr": [{"const": 0.5}]}
        }
    },
    "Fairy": {
        "core_combat": {
            "speed_bonus": {"speed.flying": {"apply": "replace", "expr": [{"add": [{"const": 10}, {"stat": "speed.walking"}]}]}}, #it's going to be added to the base speed (speed.walking is 30ft others are 0) of the specified type
            "size": {"apply": "replace", "expr": [{"const": Size.SMALL}]}, #basic is medium
        },
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": -1}]},
            "dexterity": {"apply": "add", "expr": [{"const": 2}]},
            "charisma": {"apply": "add", "expr": [{"const": 2}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["shortsword","shield","shortbow"]}]},
            "skills": {"apply": "add", "expr": [{"const": "persuasion"}]}
        },
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "spellcasting_ability": {"apply": "replace", "expr": [{"const": "charisma"}]},
            "known_spells": {"apply": "add", "expr": [{"const": "faerie fire (free 1/day)"}]},
            "known_cantrips": {"apply": "add", "expr": [{"const": "light"}]}
        },
        "other_info": {
            "add_advantage_on": {"apply": "add", "expr": [{"const": "charmed (magic-induced sleep)"}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.25}]}
        }
    },
    "Firbolg": {
        "core_combat": {
            "hp_dice": {"apply": "add", "expr": [{"const": 2}]},
        },
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 1}]},
            "constitution": {"apply": "add", "expr": [{"const": 2}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"rd_choice": simple_weapon_list}, {"rd_choice": simple_weapon_list}, "shield"]},
            "skills": {"apply": "add", "expr": [{"const": "animal handling"}]}
        },
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "spellcasting_ability": {"apply": "replaace", "expr": [{"const": "wisdom"}]},
            "known_spells": {"apply": "add", "expr": [{"const": ["detect magic (free 1/day)", "disguise self (free 1/day)"]}]}
        },
        "other_info": {
            "immunities": {"apply": "add", "expr": [{"const": "charmed (magic-induced sleep)"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": ["hidden step (free invisibility 1/rest)", ("darkvision", 60, "ft")]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.325}]}
        }
    },
    "Elementalfolk": {
        "ability_scores": {
            "constitution": {"apply": "add", "expr": [{"const": 4}]},
            "intelligence": {"apply": "add", "expr": [{"const": 1}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "known_spells": {"apply": "add", "expr": [{"const": "mage armor (free 1/day)"}]}
        },
        "other_info": {
            "overall_cr": {"apply": "add", "expr": [{"const": 0.125}]}
        }
    },
    "Sylph": {
        "core_combat": {
            "speed_bonus": {"speed.walking": {"apply": "add", "expr": [{"const": 5}]}} #it's going to be added to the base speed (speed.walking is 30ft others are 0) of the specified type
        },
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 2}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"rd_choice": random_weapon_list}, {"rd_choice": simple_weapon_list}]},
            "skills": {"apply": "add", "expr": [{"const": "acrobatics"}]}
        },
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "spellcasting_ability": {"apply": "replace", "expr": [{"const": "wisdom"}]},
            "known_spells": {"apply": "add", "expr": [{"const": "gust of wind (free 1/day)"}]},
            "known_cantrips": {"apply": "add", "expr": [{"const": "gust"}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": ["thunder", "lightning"]}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": "slow fall (reduce fall damage by 20ft)"}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.325}]}
        }
    },
    "Dryad": {
        "ability_scores": {
            "constitution": {"apply": "add", "expr": [{"const": 1}]},
            "wisdom": {"apply": "add", "expr": [{"const": 2}]},
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["club","quarterstaff","shortbow"]}]},
            "skills": {"apply": "add", "expr": [{"const": ["nature","survival"]}]}
        },
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "spellcasting_ability": {"apply": "replace", "expr": [{"const": "wisdom"}]},
            "known_spells": {"apply": "add", "expr": [{"const": "entangle (free 1/day)"}]},
            "known_cantrips": {"apply": "add", "expr": [{"const": "druidcraft"}]}
        },
        "other_info": {
            "overall_cr": {"apply": "add", "expr": [{"const": 0.0625}]}
        }
    },
    "Gnome": {
        "core_combat": {
            "size": {"apply": "replace", "expr": [{"const": Size.SMALL}]}
        },
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 1}]},
            "intelligence": {"apply": "add", "expr": [{"const": 2}]}
        },
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"const": "tinker's tools"}]},
            "skills": {"apply": "add", "expr": [{"const": "history"}]}
        },
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "spellcasting_ability": {"apply": "replace", "expr": [{"const": "intelligence"}]},
            "known_spells": {"apply": "add", "expr": [{"const": "detect magic (free 1/day)"}]},
            "known_cantrips": {"apply": "add", "expr": [{"const": "minor illusion"}]}
        },
        "other_info": {
            "immunities": {"apply": "add", "expr": [{"const": "charmed (magic-induced sleep)"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": ("darkvision", 60, "ft")}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.125}]}
        }
    },
    "Dwarf": {
        "core_combat": {
            "speed_bonus": {"speed.walking": {"apply": "add", "expr": [{"const": -5}]}}, #it's going to be added to the base speed (speed.walking is 30ft others are 0) of the specified type
        },
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 1}]},
            "constitution": {"apply": "add", "expr": [{"const": 2}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["battleaxe","warhammer","handaxe","shield"]}]},
            "armors": {"apply": "replace", "expr": [{"max": [{"const": ArmorType.MEDIUM}, {"stat": "armors"}]}]},
            "tools": {"apply": "add", "expr": [{"const": ["smith's tools","brewer's supplies","mason's tools"]}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": "poison"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": ("darkvision", 60, "ft")}]}
        }
    },
    "Tabaxi": {
        "core_combat": {
            "speed_bonus": {"speed.walking": {"apply": "add", "expr": [{"const": 10}]},
                            "speed.climbing": {"apply": "replace", "expr": [{"const": 40}]}}, #it's going to be added to the base speed (speed.walking is 30ft others are 0) of the specified type
        },
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 2}]},
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": "claws"}]},
            "skills": {"apply": "add", "expr": [{"const": ["perception","stealth"]}]}
        },
        "other_info": {
            "immunities": {"apply": "add", "expr": [{"const": "charmed (magic-induced sleep)"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": ["feline agility (free dash 1/rest)", ("darkvision", 60, "ft"),
                                        "cat's claws (natural weapons, 1d4 slashing damage)"]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.125}]}
        }
    },
    "Kenku": {
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 2}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"const": ["forgery kit", "disguise kit"]}]},
            "skills": {"apply": "add", "expr": [{"const": ["stealth", "sleight of hand"]}]}
        },
        "other_info": {
            "other_physical_features": {"apply": "add", "expr": [{"const": [("darkvision", 60, "ft"), "mimicry"]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.0625}]}
        }
    },
    "Goliath": {
        "core_combat": {
            "hp_dice": {"apply": "add", "expr": [{"const": 3}]},
        },
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 2}]},
            "constitution": {"apply": "add", "expr": [{"const": 2}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"rd_choice": simple_weapon_list}, {"rd_choice": random_weapon_list}, {"const": "shield"}]},
            "armors": {"apply": "replace", "expr": [{"max": [{"const": ArmorType.MEDIUM}, {"stat": "armors"}]}]},
            "skills": {"apply": "add", "expr": [{"const": "athletics"}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": "cold"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": "stone's endurance (free stone skin 1/rest)"}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.5}]}
        }
    },
    "Beastfolk": {
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 1}]},
            "dexterity": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": "perception"}]}
        },
        "other_info": {
            "other_physical_features": {"apply": "add", "expr": [{"const": "enhanced senses (advantage on perception checks involving smell, sight, or hearing)"}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.0625}]}
        }
    },
    "Satyr": {
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 2}]},
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": "horns"}]},
            "tools": {"apply": "add", "expr": [{"rd_choice": musical_instrument_list}]},
            "skills": {"apply": "add", "expr": [{"const": ["performance","persuasion"]}]}
        },
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "spellcasting_ability": {"apply": "replace", "expr": [{"const": "charisma"}]},
            "known_spells": {"apply": "add", "expr": [{"const": "charm person (free 1/day)"}]},
            "known_cantrips": {"apply": "add", "expr": [{"const": "minor illusion"}]}
        },
        "other_info": {
            "other_physical_features": {"apply": "add", "expr": [{"const": "horns (natural weapons, 1d4 bludgeoning damage)"}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.0625}]}
        }
    },
    "Bugbear": {
        "core_combat": {
            "speed_bonus": {"speed.walking": {"apply": "add", "expr": [{"const": 5}]}}, #it's going to be added to the base speed (speed.walking is 30ft others are 0) of the specified type
        },
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 2}]},
            "dexterity": {"apply": "add", "expr": [{"const": 1}]},
            "constitution": {"apply": "add", "expr": [{"const": 1}]},
            "intelligence": {"apply": "add", "expr": [{"const": -1}]},
            "charisma": {"apply": "add", "expr": [{"const": -1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"rd_choice": random_weapon_list}, {"rd_choice": simple_weapon_list}]},
            "armors": {"apply": "replace", "expr": [{"max": [{"const": ArmorType.LIGHT}, {"stat": "armors"}]}]},
            "skills": {"apply": "add", "expr": [{"const": ["intimidation", "stealth"]}]}
        },
        "other_info": {
            "other_physical_features": {"apply": "add", "expr": [{"const": ["long-limbed (reach increased by 5ft)",
                                        "sneaky (advantage on stealth checks in dim light or darkness)"]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.25}]}
        }
    },
    "Sentient Construct": {
        "core_combat": {
            "ac": {"apply": "add", "expr": [{"const": 2}]},
            "speed_bonus": {"speed.walking": {"apply": "subtract", "expr": [{"const": 5}]}}, #it's going to be added to the base speed (speed.walking is 30ft others are 0) of the specified type
        },
        "ability_scores": {
            "constitution": {"apply": "add", "expr": [{"const": 2}]},
            "intelligence": {"apply": "add", "expr": [{"const": 1}]},
            "charisma": {"apply": "add", "expr": [{"const": -1}]}
        },
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"const": "artisan's tools"}]},
            "skills": {"apply": "add", "expr": [{"const": "arcana"}]},
        },
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "spellcasting_ability": {"apply": "add", "expr": [{"const": "intelligence"}]},
            "spell_slots": {"spell_slots.1": 2,
                            "spell_slots.2": 1},
            "known_spells": {"apply": "add", "expr": [{"const": ["mage armor", "shield"]}]},
            "known_cantrips": {"apply": "add", "expr": [{"const": ["mending", "mage hand"]}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": "poison"}]},
            "immunities": {"apply": "add", "expr": [{"const": "diseased"}]},
            "vulnerabilities": {"apply": "add", "expr": [{"const": "cold"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": ["does not need to eat, drink, breathe, or sleep", "can concentrate on spells even while incapacitated"]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.325}]}
        }
    },
    "Giant": {
        "core_combat": {
            "speed_bonus": {"speed.walking": {"apply": "add", "expr": [{"const": 5}]}}, #it's going to be added to the base speed (speed.walking is 30ft others are 0) of the specified type
            "size": {"apply": "replace", "expr": [{"const": Size.LARGE}]}, #basic is medium
        },
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 3}]},
            "dexterity": {"apply": "add", "expr": [{"const": -1}]},
            "constitution": {"apply": "add", "expr": [{"const": 2}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"rd_choice": random_weapon_list}, {"rd_choice": simple_weapon_list}]},
            "armors": {"apply": "replace", "expr": [{"max": [{"const": ArmorType.MEDIUM}, {"stat": "armors"}]}]},
            "skills": {"apply": "add", "expr": [{"const": "athletics"}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"rd_choice": giant_element_list}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": "enlarged reach (reach increased by 5ft)"}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.325}]}
        }
    },
    "Wolfang": {
        "core_combat": {
            "speed_bonus": {"speed.walking": {"apply": "add", "expr": [{"const": 5}]}}, #it's going to be added to the base speed (speed.walking is 30ft others are 0) of the specified type
        },
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 1}]},
            "dexterity": {"apply": "add", "expr": [{"const": 2}]},
            "constitution": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["claws","bite"]}]},
            "skills": {"apply": "add", "expr": [{"const": ["perception", "survival"]}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": "diseases"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": [("darkvision", 60, "ft"), "keen hearing", "keen smell",
                                        "pack tactics (advantage on attack rolls against a creature if at least one of your allies is within 5ft of it and isn't incapacitated)",
                                        "natural weapons (claws 1d4 slashing damage, bite 1d6 piercing damage)"]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.375}]}
        }
    },
    "Dragonborn": {
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 2}]},
            "constitution": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"rd_choice": random_weapon_list}, {"rd_choice": simple_weapon_list}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"rd_choice": draconic_ancestory_list}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": ["breath weapon (15ft cone or 30ft line, 2d6 damage (same type as the ancestory type), DC 12 dex save for half)"]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.125}]}
        }
    },
    "Half-Dragon": {
        "core_combat": {
            "ac": {"apply": "add", "expr": [{"const": 2}]},
            "speed_bonus": {"speed.flying": {"apply": "replace", "expr": [{"const": 40}]}}, #it's going to be added to the base speed (speed.walking is 30ft others are 0) of the specified type
        },
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 2}]},
            "constitution": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": "bite"}]},
            "skills": {"apply": "add", "expr": [{"const": "intimidation"}]}
        },
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "spellcasting_ability": {"apply": "replace", "expr": [{"const": "charisma"}]},
            "known_cantrips": {"apply": "add", "expr": [{"rd_choice": wizard_cantrip_list}]}
        },
        "other_info": {
            "immunities": {"apply": "add", "expr": [{"rd_choice": draconic_ancestory_list}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": ["breath weapon (15ft cone or 30ft line, 2d6 damage (same type as the ancestory type), DC 12 dex save for half)",
                                        "natural weapons (bite 1d8 piercing damage)",
                                        {"rd_choice": draconic_ancestory_list}]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 1.25}]}
        }
    },
    "True Dragon": {
        "core_combat": {
            "hp": {"apply": "add", "expr": [{"const": 80}, {"multiply" : [{"stat": "hp_dice"}, {"const": 2}]}]},
            "hp_dice": {"apply": "replace", "expr": [{"const": 4}, {"multiply" : [{"stat": "hp_dice"}, {"const": 2}]}]},
            "ac": {"apply": "add", "expr": [{"const": 4}]},
            "speed_bonus": {"speed.walking": {"apply": "add", "expr": [{"const": 10}]}}, #it's going to be added to the base speed (speed.walking is 30ft others are 0) of the specified type
        },
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 1}]},
            "constitution": {"apply": "add", "expr": [{"const": 2}]},
            "charisma": {"apply": "add", "expr": [{"const": 2}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["breath weapon","claws","bite"]}]},
            "skills": {"apply": "add", "expr": [{"const": ["intimidation","perception"]}]}
        },
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "spellcasting_ability": {"apply": "replace", "expr": [{"const": "charisma"}]},
            "known_spells": {"apply": "add", "expr": [{"const": ["fear (free 1/day)", "telepathy (free at will)"]}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": "diseases"}]},
            "immunities": {"apply": "add", "expr": [{"rd_choice": draconic_ancestory_list}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": [("darkvision", 120, "ft"),
                                        "breath weapon (30ft cone or 60ft line, 4d6 damage (same type as the ancestory), DC 15 dex save for half)",
                                        "trasformation (can polymorph into dragonish (and back) form gaining flight 60ft, the huge size, natural weapons (bite 2d10 piercing damage, claw 2d6 slashing damage))",
                                        "legendary resistance (3/rest, can choose to succeed a failed saving throw)",
                                        "Legendary actions (can take 3 legendary actions at the end of another creature's turn: can use claw, or cast a spell)"]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 10.0}]}
        }
    },
    "Kobold": {
        "core_combat": {
            "size": {"apply": "replace", "expr": [{"const": Size.SMALL}]}, #basic is medium
        },
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 2}]},
            "intelligence": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["dagger","sling","shortbow"]}]},
            "skills": {"apply": "add", "expr": [{"rd_choice": random_skill_list}]}
        },
        "other_info": {
            "vulnerabilities": {"apply": "add", "expr": [{"const": "sunlight sensitivity"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": [("darkvision", 60, "ft"),
                                        "pack tactics (advantage on attack rolls against a creature if at least one of your allies is within 5ft of it and isn't incapacitated)"]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.375}]}
        }
    },
    "Lizardfolk": {
        "core_combat": {
            "ac": {"apply": "add", "expr": [{"const": 1}]},
            "speed_bonus": {"speed.swimming": {"apply": "replace", "expr": [{"const": 30}]}}, #it's going to be added to the base speed (speed.walking is 30ft others are 0) of the specified type
        },
        "ability_scores": {
            "constitution": {"apply": "add", "expr": [{"const": 2}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["bite","club","javelin","spear"]}]},
            "skills": {"apply": "add", "expr": [{"const": ["survival","perception"]}]}
        },
        "other_info": {
            "other_physical_features": {"apply": "add", "expr": [{"const": [("hold breath", 15, "minutes"), "natural weapons (bite 1d6 piercing damage)"]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.25}]}
        }
    },
    "Firefly": {
        "core_combat": {
            "speed_bonus": {"speed.walking": {"apply": "subtract", "expr": [{"const": 10}]},
                            "speed.flying": {"apply": "replace", "expr": [{"const": 40}]}}, #it's going to be added to the base speed (speed.walking is 30ft others are 0) of the specified type
            "size": {"apply": "replace", "expr": [{"const": Size.TINY}]}, #basic is medium
        },
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 2}]},
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": "sting"}]},
            "skills": {"apply": "add", "expr": [{"const": "stealth"}]}
        },
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "spellcasting_ability": {"apply": "replace", "expr": [{"const": "charisma"}]},
            "known_spells": {"apply": "add", "expr": [{"const": "faerie fire (free at will)"}]},
            "known_cantrips": {"apply": "add", "expr": [{"const": "produce flame"}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": "fire"}]},
            "vulnerabilities": {"apply": "add", "expr": [{"const": "cold"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": [("darkvision", 60, "ft"), "bioluminescence (can emit bright light in 10ft radius and dim light for additional 10ft)"]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.25}]}
        }
    },
    "Pale Knight": {
        "core_combat": {
            "ac": {"apply": "add", "expr": [{"stat": "constitution_mod"}]},
            "initiative": {"apply": "divide", "expr": [{"max": [{"stat": "dexterity_mod"}, {"const": 0}]}]},
            "speed_bonus": {"speed.walking": {"apply": "subtract", "expr": [{"const": 10}]}},  # from 30 ft base
            "size": {"apply": "replace", "expr": [{"const": Size.SMALL}]}
        },
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": -1}]},
            "constitution": {"apply": "add", "expr": [{"const": 2}]},
            "intelligence": {"apply": "add", "expr": [{"const": 1}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["dagger", "rapier"]}]},
            "tools": {"apply": "add", "expr": [{"const": "masons tools"}]},
            "skills": {"apply": "add", "expr": [{"const": ["perception", "deception"]}]}
        },
        "magic": {
            "magic_source": {"apply": "add", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "known_cantrips": {"apply": "add", "expr": [{"rd_choice": druid_cantrip_list}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": ["necrotic", "poison"]}]},
            "add_advantage_on": {"apply": "add", "expr": [{"const": "petrified"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": [
                "blind (cannot see normally)",
                ("telepathy (other Paladrins only)", 60, "ft"),
                ("thermal vision", 10, "ft"),
                "dark sustenance (does not need to eat or drink normally)",
                "mute (doesn't speak normally)"
            ]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.25}]}
        }
    },
    "Lost Goblin": {
        "core_combat": {
            "size": {"apply": "replace", "expr": [{"const": Size.SMALL}]}, #basic is medium
        },
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 2}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["shortsword", "shortbow"]}]},
            "skills": {"apply": "add", "expr": [{"const": ["insight","intimidation"]}]}
        },
        "other_info": {
            "other_physical_features": {"apply": "add", "expr": [{"const": [("darkvision", 60, "ft"), "nimble escape (can take disengage or hide action as a bonus action on each of its turns)"]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.25}]}
        }
    },
    "Hobgoblin": {
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 1}]},
            "constitution": {"apply": "add", "expr": [{"const": 1}]},
            "intelligence": {"apply": "add", "expr": [{"const": 2}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"rd_choice": random_weapon_list}]},
            "skills": {"apply": "add", "expr": [{"const": ["history","intimidation"]}]}
        },
        "other_info": {
            "other_physical_features": {"apply": "add", "expr": [{"const": [("darkvision", 60, "ft"), "martial advantage (when it or an ally within 5ft attacks with a martial weapon, can roll with advantage)"]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.325}]}
        }
    },
    "Lost Sea Goblin": {
        "core_combat": {
            "speed_bonus": {"speed.walking": {"apply": "subtract", "expr": [{"const": 5}]},
                            "speed.swimming": {"apply": "replace", "expr": [{"const": 40}]}}, #it's going to be added to the base speed (speed.walking is 30ft others are 0) of the specified type
            "size": {"apply": "add", "expr": [{"const": Size.SMALL}]}, #basic is medium
        },
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 2}]},
            "wisdom": {"apply": "add", "expr": [{"const": 2}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["trident", {"rd_choice": random_weapon_list}]}]},
            "skills": {"apply": "add", "expr": [{"const": ["athletics", "insight"]}]}
        },
        "magic": {
            "magic_source": {"apply": "add", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "spellcasting_ability": {"apply": "replace", "expr": [{"const": "wisdom"}]},
            "known_spells": {"apply": "add", "expr": [{"const": "minor illusion (free 4/day)"}]}
            },
        "other_info": {
            "other_physical_features": {"apply": "add", "expr": [{"const": [("darkvision", 60, "ft"), ("hold breath", 30, "minutes")]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.25}]}
        }
    },
    "Mushroomfolk": {
        "core_combat": {
            "speed_bonus": {"speed.walking": {"apply": "subtract", "expr": [{"const": 5}]}}, #it's going to be added to the base speed (speed.walking is 30ft others are 0) of the specified type
            "size": {"apply": "replace", "expr": [{"const": Size.SMALL}]}, #basic is medium
        },
        "ability_scores": {
            "constitution": {"apply": "add", "expr": [{"const": 2}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": "unarmed strike"}]},
            "skills": {"apply": "add", "expr": [{"const": ["nature", "medicine"]}]}
        },
        "magic": {
            "magic_source": {"apply": "add", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "spellcasting_ability": {"apply": "add", "expr": [{"const": "wisdom"}]},
            "known_spells": {"apply": "add", "expr": [{"const": "fungal spores (free 2/day)"}]},
            "known_cantrips": {"apply": "add", "expr": [{"rd_choice": druid_cantrip_list}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": "poison"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": "keen smell"}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.325}]}
        }
    },
    "Ogre": {
        "core_combat": {
            "ac": {"apply": "add", "expr": [{"const": 2}]},
            "speed_bonus": {"speed.walking": {"apply": "add", "expr": [{"const": 10}]}}, #it's going to be added to the base speed (speed.walking is 30ft others are 0) of the specified type
            "size": {"apply": "replace", "expr": [{"const": Size.LARGE}]}, #basic is medium
        },
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 2}]},
            "constitution": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["unarmed strike", "greatclub"]}]},
            "skills": {"apply": "add", "expr": [{"const": "intimidation"}]}
        },
        "other_info": {
            "other_physical_features": {"apply": "add", "expr": [{"const": [("darkvision", 60, "ft"), "powerful build (counts as one size larger for carrying capacity and push/drag/lift)",
                                        "fists of steel (natural weapons, 1d8 bluedgeoning damage)"]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.325}]}
        }
    },
    "Half-Ogre": {
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 2}]},
            "constitution": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["unarmed strike", "greatclub"]}]},
            "skills": {"apply": "add", "expr": [{"const": ["intimidation", "athletics"]}]}
        },
        "other_info": {
            "other_physical_features": {"apply": "add", "expr": [{"const": [("darkvision", 60, "ft"), "powerful build (counts as one size larger for carrying capacity and push/drag/lift)",
                                        "heavy fists (natural weapons, 1d6 bluedgeoning damage)"]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.175}]}
        }
    },
    "Insectoid": {
        "core_combat": {
            "ac": {"apply": "add", "expr": [{"stat": "constitution_mod"}]},
        },
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 2}]}
        },
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": "perception"}]}
        },
        "other_info": {
            "other_physical_features": {"apply": "add", "expr": [{"const": [
                ("darkvision", 60, "ft"),
                ("electroreception (sense electrical fields)", 30, "ft"),
                "insectoid physiology (grants an odd appeareance and natural armor, already calculated"
            ]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.25}]}
        }
    },
    "Grung": {
        "core_combat": {
            "speed_bonus": {"speed.climbing": {"apply": "replace", "expr": [{"const": 25}]}},
            "size": {"apply": "replace", "expr": [{"const": Size.SMALL}]}
        },
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 2}]},
            "constitution": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": "athletics"}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": "poison"}]},
            "add_advantage_on": {"apply": "add", "expr": [{"const": "poisoned"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": [
                "amphibious (can breathe air and water)",
                "poisonous skin (contact poison, DC 12 con save or be poisoned for 1 min)",
                "standing leap (long jump 25ft, high jump 15ft without run-up)"
            ]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.25}]}
        }
    },
    "Kling": {
        "core_combat": {
            "speed_bonus": {"speed.swimming": {"apply": "replace", "expr": [{"const": 20}]}},
            "size": {"apply": "replace", "expr": [{"const": Size.SMALL}]}
        },
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 2}]},
            "intelligence": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"const": "tinkers tools"}]},
            "skills": {"apply": "add", "expr": [{"const": ["sleight_of_hand", "survival"]}]}
        },
        "other_info": {
            "other_physical_features": {"apply": "add", "expr": [{"const": [
                ("darkvision", 60, "ft"),
                "amphibious (can breathe air and water)",
                "scavenger culture (advantage on checks to find usable materials)"
            ]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.0325}]}
        }
    },
    "Halfling": {
        "core_combat": {
            "speed_bonus": {"speed.walking": {"apply": "subtract", "expr": [{"const": 5}]}},
            "size": {"apply": "add", "expr": [{"const": Size.SMALL}]}
        },
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 2}]},
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": "stealth"}]}
        },
        "other_info": {
            "add_advantage_on": {"apply": "add", "expr": [{"const": "frightened"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": ["lucky (reroll a nat 1 on a d20)",
                                                                            "nimbleness (you can move through a creature bigger than you)"]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.0325}]}
        }
    },
    "Orc": {
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 2}]},
            "constitution": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["greataxe", "javelin"]}]}
        },
        "other_info": {
            "other_physical_features": {"apply": "add", "expr": [{"const": [("darkvision", 60, "ft"),
                                                                            "powerful build (counts as one size larger for carrying capacity and push/drag/lift)"]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.0325}]}
        }
    },
    "Plantfolk": {
        "core_combat": {
            "speed_bonus": {"speed.climbing": {"apply": "replace", "expr": [{"const": 10}]}}
        },
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 1}]},
            "constitution": {"apply": "add", "expr": [{"const": 2}]},
            "wisdom": {"apply": "add", "expr": [{"const": 2}]},
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["dagger", "quarterstaff", "sickle"]}]},
            "tools": {"apply": "add", "expr": [{"const": ["herbalism kit", "alchemist supplies"]}]},
            "skills": {"apply": "add", "expr": [{"const": ["nature", "perception", "survival"]}]}
        },
        "magic": {
            "magic_source": {"apply": "add", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "known_spells": {"apply": "add", "expr": [{"const": ["entangle (free at will)", "goodberry (free 1/day)"]}]},
            "known_cantrips": {"apply": "add", "expr": [{"const": "druidcraft"}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": "poison"}]},
            "vulnerabilities": {"apply": "add", "expr": [{"rd_choice": plantfolk_vulnerability_list}]},
            "add_advantage_on": {"apply": "add", "expr": [{"const": ["nature", "herbalism kit", "prone", "stealth (in foliage)"]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.5}]}
        }
    },
    "Tiefling": {
        "ability_scores": {
            "intelligence": {"apply": "add", "expr": [{"const": 1}]},
            "charisma": {"apply": "add", "expr": [{"const": 2}]}
        },
        "magic": {
            "magic_source": {"apply": "add", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "known_cantrips": {"apply": "add", "expr": [{"const": "thaumaturgy"}]},
            "known_spells": {"apply": "add", "expr": [{"const": ["disguise self (free 1/day)", "hellish rebuke (free 1/day)"]}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": "fire"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": ("darkvision", 60, "ft")}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.125}]}
        }
    },
    "Demonoid": {
        "core_combat": {
            "initiative": {"apply": "add", "expr": [{"stat": "charisma_mod"}]},
            "speed_bonus": {"speed.flying": {"apply": "replace", "expr": [{"const": 15}]}}
        },
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 1}]},
            "dexterity": {"apply": "add", "expr": [{"const": 1}]},
            "constitution": {"apply": "add", "expr": [{"const": 1}]},
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["dagger", "longsword", "shortsword"]}, {"rd_choice": exotic_weapon_list}]},
            "skills": {"apply": "add", "expr": [{"const": ["intimidation", "arcana"]}]}
        },
        "magic": {
            "magic_source": {"apply": "add", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "known_spells": {"apply": "add", "expr": [{"const": "hellish rebuke (free at will)"}]},
            "known_cantrips": {"apply": "add", "expr": [{"const": "thaumaturgy"}, {"rd_choice": wizard_cantrip_list}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": "fire"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": [
                "demonic heritage (can recall demonic powers, manifests as luminescent horns, wings or tail)",
                ("darkvision", 60, "ft")
            ]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.75}]}
        },
    },
    "Yuan-Ti": {
        "ability_scores": {
            "intelligence": {"apply": "add", "expr": [{"const": 1}]},
            "charisma": {"apply": "add", "expr": [{"const": 2}]}
        },
        "magic": {
            "magic_source": {"apply": "add", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "known_cantrips": {"apply": "add", "expr": [{"const": "poison spray"}]},
            "known_spells": {"apply": "add", "expr": [{"const": "suggestion (free 1/day)"}]}
        },
        "other_info": {
            "immunities": {"apply": "add", "expr": [{"const": "poison"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": [("darkvision", 60, "ft"), "magic resistance (advantage vs spells that force a saving throw)"]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.75}]}
        }
    },
    "Demon": {
        "core_combat": {
            "hp": {"apply": "add", "expr": [{"multiply": [{"stat": "proficiency_bonus"}, {"stat": "level"}, {"const": 3}]}]},
            "initiative": {"apply": "add", "expr": [{"stat": "charisma_mod"}]},
            "speed_bonus": {"speed.flying": {"apply": "replace", "expr": [{"const": 30}]}}
        },
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 2}]},
            "charisma": {"apply": "add", "expr": [{"const": 2}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["dagger", "longsword", "shortsword"]}, {"rd_choice": exotic_weapon_list}]},
            "skills": {"apply": "add", "expr": [{"const": ["intimidation", "arcana"]}]}
        },
        "magic": {
            "magic_source": {"apply": "add", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "known_spells": {"apply": "add", "expr": [{"const": ["darkness (free 1/day)", "teleport (free 1/day)", "hellish rebuke (free at will)"]}]},
            "known_cantrips": {"apply": "add", "expr": [{"const": ["thaumaturgy", "message"]}, {"rd_choice": wizard_cantrip_list}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": ["fire", "cold", "lightning", "force"]}]},
            "immunities": {"apply": "add", "expr": [{"const": ["charmed", "frightened"]}]},
            "vulnerabilities": {"apply": "add", "expr": [{"const": ["radiant", "necrotic"]}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": [("darkvision", 120, "ft"),
                                        "regeneration (regain 5 HP at the start of its turn if it has at least 1 HP)",
                                        "demonic taunt (once per turn, can deal extra 7 (2d6) necrotic damage to a creature it hits with a weapon attack)",
                                        ("true sight", 45, "ft")]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 3.75}]}
        }
    },
    "Salamanderman": {
        "core_combat": {
            "speed_bonus": {"speed.swimming": {"apply": "replace", "expr": [{"const": 20}]}}
        },
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 1}]},
            "dexterity": {"apply": "add", "expr": [{"const": 2}]},
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["dagger", "shortsword"]}, {"rd_choice": simple_weapon_list}]},
            "skills": {"apply": "add", "expr": [{"const": ["survival", "nature"]}]}
        },
        "magic": {
            "magic_source": {"apply": "add", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "known_cantrips": {"apply": "add", "expr": [{"rd_choice": wizard_cantrip_list}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": "fire"}]},
            "add_advantage_on": {"apply": "add", "expr": [{"const": "athletics (when balance is needed)"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": [
                "regenerative skin (heals minor wounds faster for 1d4 HP at the start of its turn)",
                "tail can be used for balance or minor attacks (1d4 bludgeoning)",
                ("darkvision", 60, "ft")
            ]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.75}]}
        }
    },
    "Oni": {
        "core_combat": {
            "initiative": {"apply": "add", "expr": [{"stat": "dexterity_mod"}]}
        },
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 2}]},
            "dexterity": {"apply": "add", "expr": [{"const": 1}]},
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["longsword", "katana", "shortsword"]}, {"rd_choice": martial_weapon_list}]},
            "skills": {"apply": "add", "expr": [{"const": "intimidation"}]}
        },
        "magic": {
            "magic_source": {"apply": "add", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "known_cantrips": {"apply": "add", "expr": [{"const": "fire bolt"}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": "fire"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": [
                ("darkvision", 60, "ft"),
                "horns (natural weapons, 1d6 piercing damage)",
                "innate flame affinity (fire generate by your spells is deep red or purple)"
            ]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.375}]}
        }
    },
    "Kijin": {
        "core_combat": {
            "initiative": {"apply": "add", "expr": [{"stat": "dexterity_mod"}, {"const": 2}]},
            "size": {"apply": "replace", "expr": [{"const": Size.MEDIUM}]}
        },
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 2}]},
            "intelligence": {"apply": "add", "expr": [{"const": 1}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["longsword", "katana", "longbow"]}, {"rd_choice": martial_weapon_list}]},
            "skills": {"apply": "add", "expr": [{"const": "arcana"}]}
        },
        "magic": {
            "magic_source": {"apply": "add", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "known_spells": {"apply": "add", "expr": [{"const": ["mage armor (free at will)", "detect magic (free 1/day)"]}]},
            "known_cantrips": {"apply": "add", "expr": [{"rd_choice": wizard_cantrip_list}, "fire bolt"]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": "fire"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": [
                ("darkvision", 60, "ft"),
                ("magic vision", 30, "ft"),
                "innate fire affinity (fire created by your spells is a colour of your choice)"
            ]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 1}]}
        }
    },
    "Majin": {
        "core_combat": {
            "initiative": {"apply": "add", "expr": [{"stat": "dexterity_mod"}, {"const": 5}]},
            "ac": {"apply": "add", "expr": [{"stat": "constitution_mod"}]}
        },
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 2}]},
            "dexterity": {"apply": "add", "expr": [{"const": 2}]},
            "charisma": {"apply": "add", "expr": [{"const": 2}]}
        },
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["perception", "intimidation"]}]}
        },
        "magic": {
            "magic_source": {"apply": "add", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "known_spells": {"apply": "add", "expr": [{"const": ["mage armor (free at will)", "detect magic (free at will)"]}]},
            "known_cantrips": {"apply": "add", "expr": [{"rd_choice": wizard_cantrip_list}, {"rd_choice": wizard_cantrip_list}, "fire bolt"]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": ["fire", "necrotic"]}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": [
                ("darkvision", 60, "ft"),
                ("thermal vision", 10, "ft"),
                ("tremorsense", 10, "ft"),
                "heightened senses (advantage on perception checks involving smell, sight, or hearing)",
                "overwhelming presence (once per day, force all creatures within 30ft that can see you to make a DC 15 wisdom saving throw or be frightened for 1 minute)"
            ]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 2.0}]}
        }
    },
    "Strix": {
        "ability_scores": {
            "intelligence": {"apply": "add", "expr": [{"const": 2}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]},
            "constitution": {"apply": "add", "expr": [{"const": -1}]}
        },
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["insight", "arcana"]}]}
        },
        "magic": {
            "magic_source": {"apply": "add", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "known_cantrips": {"apply": "add", "expr": [{"rd_choice": wizard_cantrip_list}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": "psychic"}]},
            "add_advantage_on": {"apply": "add", "expr": [{"const": ["charmed", "frightened"]}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": [
                "tentacle manifestation (can grow/absorb grown tentacles from the back)",
                "grown tentacles can manipulate objects but cannot wield weapons",
                "self-replication capable (rare, slow process)"
            ]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.175}]}
        }
    },
    "Nightmare": {
        "core_combat": {
            "hp": {"apply": "divide", "expr": [{"const": 2}]},
        },
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": -1}]},
            "dexterity": {"apply": "add", "expr": [{"const": 1}]},
            "intelligence": {"apply": "add", "expr": [{"const": 1}]},
            "charisma": {"apply": "add", "expr": [{"const": 2}]}
        },
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["deception", "insight"]}]}
        },
        "magic": {
            "magic_source": {"apply": "add", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "spellcasting_ability": {"apply": "replace", "expr": [{"const": "charisma"}]},
            "spell_slots": {"spell_slots.1": 2,
                            "spell_slots.2": 2},
            "known_spells": {"apply": "add", "expr": [{"const": ["sleep (free 1/day)", "cause fear (free 1/day)"]}]},
            "known_cantrips": {"apply": "add", "expr": [{"const": ["minor illusion", "friendship"]}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": "psychic"}]},
            "immunities": {"apply": "add", "expr": [{"const": "magical sleep"}]},
            "add_advantage_on": {"apply": "add", "expr": [{"const": "frightened"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": [
                "shapeshifter (humanoid forms only, still a shadowy halo remains)",
                "nightmare induction (creatures that sleep within 30ft may suffer disturbing dreams and not gain benefits of a long rest at your discrection)",
                "dream-feeding (regain 2d6 hp after inducing a nightmare)"
            ]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.25}]}
        }
    },
    "Celestial": {
        "core_combat": {
            "initiative": {"apply": "add", "expr": [{"stat": "wisdom_mod"}]},
            "speed_bonus": {"speed.flying": {"apply": "replace", "expr": [{"const": 15}]}}
        },
        "ability_scores": {
            "constitution": {"apply": "add", "expr": [{"const": 1}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]},
            "charisma": {"apply": "add", "expr": [{"const": 2}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"rd_choice": simple_weapon_list}, {"rd_choice": martial_weapon_list}]},
            "skills": {"apply": "add", "expr": [{"const": "insight"}]}
        },
        "magic": {
            "magic_source": {"apply": "add", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "known_spells": {"apply": "add", "expr": [{"const": ["cure wounds (free 3/day)", "protection from evil and good (free 1/day)"]}]},
            "known_cantrips": {"apply": "add", "expr": [{"const": ["thaumaturgy", "light"]}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": "radiant"}]},
            "add_advantage_on": {"apply": "add", "expr": [{"const": "frightened"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": [
                "celestial heritage (can manifest wings of light, halo and/or radiant tail)",
                ("darkvision", 60, "ft"),
                ("true sight", 30, "ft")
            ]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 1.0}]}
        }
    },
    "Angel": {
        "core_combat": {
            "hp": {"apply": "add", "expr": [{"multiply": [{"stat": "proficiency_bonus"}, {"stat": "level"}, {"const": 3}]}]},
            "ac": {"apply": "add", "expr": [{"stat": "proficiency_bonus"}]},
            "speed_bonus": {"speed.flying": {"apply": "replace", "expr": [{"const": 30}]}}
        },
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 2}]},
            "constitution": {"apply": "add", "expr": [{"const": 2}]},
            "intelligence": {"apply": "add", "expr": [{"const": 1}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]},
            "charisma": {"apply": "add", "expr": [{"const": 2}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["spear", "longsword", "longbow"]}, {"rd_choice": random_weapon_list}]},
            "armors": {"apply": "add", "expr": [{"max": [{"const": ArmorType.HEAVY}, {"stat": "armors"}]}]},
            "skills": {"apply": "add", "expr": [{"const": ["insight", "arcana"]}]},
            "saving_throws": {"apply": "add", "expr": [{"const": ["wisdom", "charisma"]}]}
        },
        "magic": {
            "magic_source": {"apply": "add", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "known_spells": {"apply": "add", "expr": [{"const": ["shield of faith (free at will)", "lesser restoration (free 1/day)"]}]},
            "known_cantrips": {"apply": "add", "expr": [{"const": ["light", "thaumaturgy"]}, {"rd_choice": cleric_cantrip_list}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": ["radiant", "necrotic"]}]},
            "immunities": {"apply": "add", "expr": [{"const": ["charmed", "frightened"]}]},
            "vulnerabilities": {"apply": "add", "expr": [{"const": ["fire", "cold", "lightning", "force"]}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": [
                "divine regeneration (regain 5 hp at the start of its turn if it has at least 1 hp)",
                "angelic touch (heals a creature or mends an object for 2d4 + 3 hp as an action, on touch)",
                ("darkvision", 120, "ft"),
                ("true sight", 30, "ft")
            ]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 3.75}]}
        }
    },
    "Aarakocra": {
        "core_combat": {
            "speed_bonus": {"speed.flying": {"apply": "replace", "expr": [{"const": 50}]}} #it's going to be added to the base speed (speed.walking is 30ft others are 0) of the specified type
        },
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 2}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },
        "other_info": {
            "other_physical_features": {"apply": "add", "expr": [{"const": ["keen sight (advantage on perception checks that rely on sight)", "talons (natural weapons, 1d4 slashing)"]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.5}]}
        }
    },
    "Aasimar": {
        "ability_scores": {
            "charisma": {"apply": "add", "expr": [{"const": 2}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },
        "magic": {
            "magic_source": {"apply": "add", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "known_cantrips": {"apply": "add", "expr": [{"const": "light"}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": ["radiant", "necrotic"]}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": [
                ("darkvision", 60, "ft"),
                {"rd_choice": aasimar_transformation_list}
            ]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.125}]}
        }
    },
    "Moonling": {
        "core_combat": {
            "speed_bonus": {"speed.walking": {"apply": "subtract", "expr": [{"const": 5}]}},
            "size": {"apply": "replace", "expr": [{"const": Size.SMALL}]}
        },
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": -1}]},
            "dexterity": {"apply": "add", "expr": [{"const": 2}]},
            "intelligence": {"apply": "add", "expr": [{"const": 1}]},
            "wisdom": {"apply": "add", "expr": [{"const": 2}]}
        },
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["survival", "perception"]}]}
        },
        "other_info": {
            "add_advantage_on": {"apply": "add", "expr": [{"const": ["stealth (in moonlight)", "perception (in moonlight)", "survival (when tracking creatures)"]}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": [
                "light-perception vision (cannot see shapes or colors, only light intensity; still gets blinded by magical darkness)",
                ("tremorsense", 30, "ft"),
                ("magnetosense", 60, "ft"),
                "generational grudge (once a Moonling has been harmed by a creature, that creature has disadvantage on charisma checks against Moonlings of the same community for 150 years)"
            ]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.25}]}
        }
    },
    "Foxling": {
        "core_combat": {
            "speed_bonus": {"speed.walking": {"apply": "add", "expr": [{"const": 5}]}}
        },
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 2}]},
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["heavy crossbow", "spear", "war fan"]}, {"rd_choice": random_weapon_list}]},
            "skills": {"apply": "add", "expr": [{"const": ["stealth", "insight"]}]}
        },
        "magic": {
            "magic_source": {"apply": "add", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "known_cantrips": {"apply": "add", "expr": [{"const": "minor illusion"}]}
        },
        "other_info": {
            "other_physical_features": {"apply": "add", "expr": [{"const": [("darkvision", 60, "ft"),
                "fox senses (recognizes individuals by scent and magical trace: has advantage on uncovering true identities)",
                ("thermal vision", 15, "ft"),
                "natural agility (advantage on dexterity saving throws against effects you can see the source of, such as traps and spells)"
            ]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.375}]}
        }
    },
    "Shadowkin": {
        "core_combat": {
            "ac": {"apply": "add", "expr": [{"const": 4}]}
        },
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 1}]},
            "dexterity": {"apply": "add", "expr": [{"const": 1}]},
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "armors": {"apply": "add", "expr": [{"max": [{"const": ArmorType.HEAVY}, {"stat": "armors"}]}]},
            "weapons": {"apply": "add", "expr": [{"const": "shield"}, {"rd_choice": simple_weapon_list}, {"rd_choice": random_weapon_list}]},
            "skills": {"apply": "add", "expr": [{"const": "intimidation"}]}
        },
        "magic": {
            "magic_source": {"apply": "add", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "known_cantrips": {"apply": "add", "expr": [{"rd_choice": wizard_cantrip_list}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": "necrotic"}]},
            "add_advantage_on": {"apply": "add", "expr": [{"const": "frightened"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": [
                ("darkvision", 60, "ft"),
                "armor shell (can inhabit incomplete or abandoned armor that drops if defeated, gaining the armor's AC bonus and any other feature)"
            ]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 1.0}]}
        }
    },
    "Wisp": {
        "core_combat": {
            "ac": {"apply": "add", "expr": [{"const": +5}]},
            "initiative": {"apply": "add", "expr": [{"stat": "proficiency_bonus"}]},
            "speed_bonus": {"speed.flying": {"apply": "replace", "expr": [{"const": 30}]}},
            "size": {"apply": "replace", "expr": [{"const": Size.TINY}]}
        },
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": -2}]},
            "dexterity": {"apply": "add", "expr": [{"const": 2}]},
            "constitution": {"apply": "add", "expr": [{"const": -1}]},
            "intelligence": {"apply": "add", "expr": [{"const": 1}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]},
            "charisma": {"apply": "add", "expr": [{"const": 2}]}
        },
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["arcana", "stealth"]}]},
            "saving_throws": {"apply": "add", "expr": [{"const": ["dexterity", "wisdom"]}]}
        },
        "magic": {
            "magic_source": {"apply": "add", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "spellcasting_ability": {"apply": "replace", "expr": [{"const": "charisma"}]},
            "spell_slots": {"spell_slots.1": 2},
            "known_cantrips": {"apply": "add", "expr": [{"rd_choice": [{"divide": [wizard_cantrip_list, ["light", "mage hand", "minor illusion"]]}]}, "light", "mage hand", "minor illusion"]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": ["lightning", "poison"]}]},
            "vulnerabilities": {"apply": "add", "expr": [{"const": ["bludgeoning (nonmagical)", "piercing (nonmagical)", "slashing (nonmagical)"]}]},
            "add_disadvantage_on": {"apply": "add", "expr": [{"const": "stealth (in dim light or darkness)"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": [
                "incorporeal form (can pass through small openings, 1 inch wide, cannot wear armor or carry objects)",
                "glowing body (light radius at wull up to 10ft, dim light 10 ft)",
                "possessive ability (can attempt to possess a willing or incontious humanoid once per short rest, duration 1 minute)",
                "hovering flight (hovers and flyes)"
            ]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 2.0}]}
        }
    },
    "Voidling": {
        "core_combat": {
            "speed_bonus": {"speed.walking": {"apply": "subtract", "expr": [{"const": 5}]}},
            "size": {"apply": "replace", "expr": [{"const": Size.SMALL}]}
        },
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": -2}]},
            "dexterity": {"apply": "add", "expr": [{"const": 2}]},
            "intelligence": {"apply": "add", "expr": [{"const": 1}]},
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["dagger", "rapier"]}, {"rd_choice": simple_weapon_list}]},
            "tools": {"apply": "add", "expr": [{"const": ["tinkers tools", "jewelers tools"]}]},
            "skills": {"apply": "add", "expr": [{"const": "stealth"}]}
        },
        "magic": {
            "magic_source": {"apply": "add", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "known_cantrips": {"apply": "add", "expr": [{"rd_choice": wizard_cantrip_list}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": "necrotic"}]},
            "add_disadvantage_on": {"apply": "add", "expr": [{"const": ["perception (sight, under direct sunlight)", "attack rolls (if sight is needed under direct sunlight)"]}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": [
                ("darkvision", 60, "ft"),
                ("telepathy (only in Voshedi)", 60, "ft"),
                "dark sustenance (does not need to eat or drink normally)",
                "darknesssynthesis (inverted photosynthesis)",
                "mute (doesn't speak normally)"
            ]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.0325}]}
        }
    },
    "Lycanthrope": {
        "core_combat": {
            "ac": {"apply": "add", "expr": [{"const": 2}]}
        },
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 2}]},
            "constitution": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": "perception"}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": ["bludgeoning (nonmagical)", "piercing (nonmagical)", "slashing (nonmagical)"]}]},
            "vulnerabilities": {"apply": "add", "expr": [{"const": ["silvered weapons"]}]},
            "add_advantage_on": {"apply": "add", "expr": [{"const": ["perception (smell)"]}]},
            "other_physical_features": {"apply": "add", "expr": [
                "hybrid nightime transformation (can transform into hybrid form only at night; transformation is more severe the more the moon is visible)",
                {"rd_choice": lycantrope_natural_weapons_list}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 1.25}]}
        }
    },
    "Sentient Undead": {
        "ability_scores": {
            "constitution": {"apply": "add", "expr": [{"const": 2}]},
            "intelligence": {"apply": "add", "expr": [{"const": 1}]},
            "charisma": {"apply": "add", "expr": [{"const": -1}]}
        },
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": "history"}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": "necrotic"}]},
            "immunities": {"apply": "add", "expr": [{"const": ["poison", "disease"]}]},
            "vulnerabilities": {"apply": "add", "expr": [{"const": "radiant"}]},
            "add_advantage_on": {"apply": "add", "expr": [{"const": "frightened"}]},
            "add_disadvantage_on": {"apply": "add", "expr": [{"const": "charisma checks (dealing with the living)"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": "does not need food or air" }]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.25}]}
        }
    },
    "Starborn": {
        "core_combat": {
            "hp": {"apply": "add", "expr": [{"stat": "proficiency_bonus"}, {"const": 20}]},
            "hp_dice": {"apply": "replace", "expr": [{"const": 7}]},
            "initiative": {"apply": "add", "expr": [{"stat": "proficiency_bonus"}]},
            "speed_bonus": {"speed.walking": {"apply": "add", "expr": [{"const": 10}]},
                            "speed.flying": {"apply": "replace", "expr": [{"const": 20}]}},
        },
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": -1}]},
            "dexterity": {"apply": "add", "expr": [{"const": 2}]},
            "constitution": {"apply": "add", "expr": [{"const": -1}]},
            "intelligence": {"apply": "add", "expr": [{"const": 2}]},
            "wisdom": {"apply": "add", "expr": [{"const": 4}]},
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["arcana", "history", "persuasion"]}]},
            "saving_throws": {"apply": "add", "expr": [{"const": ["intelligence", "charisma", "constitution"]}]}
        },
        "magic": {
            "magic_source": {"apply": "add", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "spellcasting_ability": {"apply": "replace", "expr": [{"const": "wisdom"}]},
            "spell_slots": {
                "spell_slots.1": {"apply": "add", "expr": [{"const": 4}]},
                "spell_slots.2": {"apply": "add", "expr": [{"const": 3}]},
                "spell_slots.3": {"apply": "add", "expr": [{"const": 3}]},
                "spell_slots.4": {"apply": "add", "expr": [{"const": 3}]},
                "spell_slots.5": {"apply": "add", "expr": [{"const": 3}]},
                "spell_slots.6": {"apply": "add", "expr": [{"const": 2}]},
                "spell_slots.7": {"apply": "add", "expr": [{"const": 2}]},
                "spell_slots.8": {"apply": "add", "expr": [{"const": 2}]},
                "spell_slots.9": {"apply": "add", "expr": [{"const": 2}]}
            },
            "known_spells": {"apply": "add", "expr": [{"const": ["wish", "meteor swarm", "plane shift", "disintegrate", "magic missle", "counterspell", "detect magic"]}]},
            "known_cantrips": {"apply": "add", "expr": [{"const": ["light", "fire bolt"]}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": ["radiant", "force"]}]},
            "immunities": {"apply": "add", "expr": [{"const": ["diseased", "exhaustion (nonmagical)"]}]},
            "vulnerabilities": {"apply": "add", "expr": [{"const": "psychic"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": [
                "stellar core (no need for air, food or sleep)",
                "energy dependency (at 16 spell slots or less, cannot fly and all the resistances are lost; at 5 spell slots or less gains mortal needs and looses immunity to exaustion effects; at 0 suffer from 1d8 + 2 damage for every half hour without sleep)",
                "slow recharge (regain spell slots only up to the 4th level after a long rest, plus 2 additional slot of the lowest level spent over 5th)",
                "half-familiar (you can bond with an other humanoid with a ritual: Stellar Covenant, 9th-level transmutation (ritual), Casting Time: Action, Range: Touch, Components: V, S, M (a focus attuned to stellar energy worth at least 10,000 gp, consumed), Duration: Until broken, Description: this ritual forges a one-way metaphysical bond between a Starborn and a single willing creature, designating that creature as the Starborn's Chosen. In exchange of a predefined thing, the Chosen can order the Starborn to act. The pact can be broken only by death of either one. The pact is exclusive.)",
                "bond-relyant caster (can cast spells above the 4th level only for a chosen bonded creature)",
                "restricted attunement (only one weapon (that act as focus) or focus of choice)",
                "fatigue sensitivity (disadvantage on constitution saving throws against exhaustion effects)",
                ("darkvision", 120, "ft"),
                ("thermal vision", 30, "ft"),
                ("tremorsense", 30, "ft"),
                ("true sight", 15, "ft")
            ]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 13.5}]}
        }
    },
    "Crystalborn": {
        "core_combat": {
            "size": {"apply": "replace", "expr": [{"const": Size.SMALL}]}
        },
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": -2}]},
            "constitution": {"apply": "add", "expr": [{"const": 2}]},
            "intelligence": {"apply": "add", "expr": [{"const": 2}]},
            "wisdom": {"apply": "add", "expr": [{"const": 2}]},
            "charisma": {"apply": "add", "expr": [{"const": 2}]}
        },
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"const": "artisan tools"}]},
            "skills": {"apply": "add", "expr": [{"const": ["arcana", "perception"]}]}
        },
        "magic": {
            "magic_source": {"apply": "add", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "known_cantrips": {"apply": "add", "expr": [{"const": "light"}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": "psychic"}]},
            "vulnerabilities": {"apply": "add", "expr": [{"const": "thunder"}]},
            "add_advantage_on": {"apply": "add", "expr": [{"const": "arcana"}]},
            "add_disadvantage_on": {"apply": "add", "expr": [{"const": "stealth"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": ("darkvision", 60, "ft")}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.375}]}
        }
    },
    "Changeling": {
        "ability_scores": {
            "charisma": {"apply": "add", "expr": [{"const": 2}]},
            "dexterity": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": "deception"}]}
        },
        "other_info": {
            "add_advantage_on": {"apply": "add", "expr": [{"const": "deception (related to identity manouvers)"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": "shapechanger (humanoid appearance only)"}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.0325}]}
        }
    },
    "True Vampire": {
        "core_combat": {
            "hp": {"apply": "add", "expr": [{"multiply": [{"stat": "constitution_mod"}, {"stat": "level"}]}, {"multiply": [{"stat": "proficiency_bonus"}, {"stat": "level"}]}]},
            "hp_dice": {"apply": "replace", "expr": [{"const": 9}]},
            "ac": {"apply": "add", "expr": [{"const": 1}]},
            "initiative": {"apply": "add", "expr": [{"stat": "charisma_mod"}]},
            "speed_bonus": {
                "speed.walking": {"apply": "add", "expr": [{"const": 5}]},
                "speed.flying": {"apply": "replace", "expr": [{"const": 30}]}
            }
        },
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 1}]},
            "dexterity": {"apply": "add", "expr": [{"const": 2}]},
            "constitution": {"apply": "add", "expr": [{"const": 1}]},
            "charisma": {"apply": "add", "expr": [{"const": 2}]}
        },
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"const": "brewer supplies"}]},
            "skills": {"apply": "add", "expr": [{"const": ["perception", "persuasion"]}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": "necrotic"}]},
            "immunities": {"apply": "add", "expr": [{"const": ["diseases", "poison", "exhaustion (non-magical)", "aging effects"]}]},
            "add_advantage_on": {"apply": "add", "expr": [{"const": "death effects"}]},
            "add_disadvantage_on": {"apply": "add", "expr": [{"const": "perception (when garlic is in 10ft)"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": [
                ("darkvision", 120, "ft"),
                "enhanced senses (advantage on perception checks relying on smell, taste, or hearing)",
                "no heartbeat",
                "does not need to breathe",
                "regeneration (regain hit points equal to proficiency bonus at the start of turn if at least 1 HP and has consumed blood in the last 24 hours)",
                "phase step (can move through solid objects up to 10ft as difficult terrain)",
                "flight (hover; cannot wear heavy armor)",
                "mist form (once per short rest, transform into mist for 1 minute; cannot attack or cast spells, can pass through tiny openings, speed becomes flying 40ft)",
                "no reflection (mirrors and reflective surfaces do not show the creature)",
                "draining weapons (the vampire's natural weapons, any weapon it is proficient with, and every spell that deals damage throught an attack roll, deal extra necrotic damage equal to proficiency bonus on a hit, and the vampire regains hit points equal to the necrotic damage dealt)"
            ]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 5.0}]}
        }
    },
    "Spectre": {
        "core_combat": {
            "hp_dice": {"apply": "subtract", "expr": [{"min": [{"stat": "proficiency_bonus"}, {"const": 3}]}]},
            "speed_bonus": {"speed.flying": {"apply": "replace", "expr": [{"const": 30}]}}
        },
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": -2}]},
            "dexterity": {"apply": "add", "expr": [{"const": 1}]},
            "constitution": {"apply": "add", "expr": [{"const": -2}]},
            "intelligence": {"apply": "add", "expr": [{"const": 1}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["perception", "stealth"]}]}
        },
        "magic": {
            "magic_source": {"apply": "add", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "known_cantrips": {"apply": "add", "expr": [{"const": "thaumaturgy"}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": ["necrotic", "psychic"]}]},
            "immunities": {"apply": "add", "expr": [{"const": ["poison", "diseased", "poisoned"]}]},
            "vulnerabilities": {"apply": "add", "expr": [{"const": "radiant"}]},
            "add_advantage_on": {"apply": "add", "expr": [{"const": "stealth"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": [
                "incorporeal movement (can move through solid objects as if they're difficult terrain)",
                ("darkvision", 60, "ft"),
                ("spectral sense (sense living creatures)", 60, "ft")
            ]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.0325}]}
        }
    },
    "Triton": {
        "core_combat": {
            "speed_bonus": {"speed.swimming": {"apply": "replace", "expr": [{"const": 30}]}}
        },
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 1}]},
            "constitution": {"apply": "add", "expr": [{"const": 1}]},
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["trident", "spear"]}]}
        },
        "magic": {
            "magic_source": {"apply": "add", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "known_spells": {"apply": "add", "expr": [{"const": "fog cloud (free 1/day)"}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": "cold"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": [
                "amphibious (breathe air and water)",
                "aquatic adaptation (water contact reveals scale skin, gills, webbed fingers/toes)",
                ("darkvision", 120, "ft")
            ]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.0325}]}
        }
    },
    "Mermaid": {
        "core_combat": {
            "speed_bonus": {"speed.walking": {"apply": "remove", "expr": [{"const": 20}]},
                            "speed.swimming": {"apply": "replace", "expr": [{"const": 45}]}}
        },
        "ability_scores": {
            "constitution": {"apply": "add", "expr": [{"const": 1}]},
            "charisma": {"apply": "add", "expr": [{"const": 2}]}
        },
        "magic": {
            "magic_source": {"apply": "add", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "known_cantrips": {"apply": "add", "expr": [{"const": ["shape water", "minor illusion"]}]},
            "known_spells": {"apply": "add", "expr": [{"const": ["water breathing (free at will)", "charm person (free at will)"]}]}
        },
        "other_info": {
            "other_physical_features": {"apply": "add", "expr": [{"const": "amphibious (breath air and water)"}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.375}]}
        }
    },
    "Nymph": {
        "ability_scores": {
            "wisdom": {"apply": "add", "expr": [{"const": 1}]},
            "charisma": {"apply": "add", "expr": [{"const": 2}]}
        },
        "proficiencies": {
            "saving_throws": {"apply": "add", "expr": [{"const": "dexterity"}]}
        },
        "magic": {
            "magic_source": {"apply": "add", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "known_spells": {"apply": "add", "expr": [{"const": ["charm person (free 3/day)", "entangle (free at will)", "speak with plants (free 3/day)"]}]}
        },
        "other_info": {
            "add_advantage_on": {"apply": "add", "expr": [{"const": "charmed"}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.5}]}
        }
    },
    "Turtoid": {
        "core_combat": {
            "ac": {"apply": "add", "expr": [{"const": 1}]},
            "initiative": {"apply": "subtract", "expr": [{"stat": "dexterity_mod"}]},
            "speed_bonus": {"speed.walking": {"apply": "subtract", "expr": [{"const": 5}]},
                            "speed.swimming": {"apply": "replace", "expr": [{"const": 20}]}}
        },
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": -1}]},
            "constitution": {"apply": "add", "expr": [{"const": 2}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["club", "spear"]}]},
            "skills": {"apply": "add", "expr": [{"const": "survival"}]},
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": "cold"}]},
            "add_advantage_on": {"apply": "add", "expr": [{"const": "strength (carrying or pushing)"}]},
            "add_disadvantage_on": {"apply": "add", "expr": [{"const": "dexterity saving throws"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": [
                "tough shell (can retract as a bonus action to increase AC by 3; while retracted, cannot attack or cast spells (but doesn't loose concentration), and speed is reduced to 5ft)",
                ("hold breath", 15, "minutes")
            ]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.125}]}
        }
    },
    "Gooba": {
        "core_combat": {
            "speed_bonus": {"speed.walking": {"apply": "subtract", "expr": [{"const": 10}]},
                            "speed.swimming": {"apply": "replace", "expr": [{"const": 30}]}}
        },
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 2}]},
            "constitution": {"apply": "add", "expr": [{"const": 2}]},
            "intelligence": {"apply": "add", "expr": [{"const": 1}]},
            "charisma": {"apply": "add", "expr": [{"const": -1}]}
        },
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["stealth", "athletics"]}]}
        },
        "other_info": {
            "add_disadvantage_on": {"apply": "add", "expr": [{"const": ["perception (sight, under direct sunlight)", "attack rolls (if sight is needed under direct sunlight)"]}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": [
                "amphibious (can breathe air and water)",
                "dehydration weakness (after 24 hours without at least 2 hours submerged in water, gain one level of exhaustion per day)",
                "tentacular limbs (can interact with objects, grapple, or climb using tentacles; advantage on grapple checks)",
                "chromatic shift (using an action it can change skin color briefly to hide; gains advantage on the stealth check)",
                "ink burst (once per short rest, release ink in a 10ft radius underwater, heavily obscured for 1 minute)",
                ("darkvision", 60, "ft")
            ]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.325}]}
        }
    },
    "Banshee": {
        "core_combat": {
            "speed_bonus": {"speed.flying": {"apply": "replace", "expr": [{"const": 30}]}}
        },
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": -1}]},
            "constitution": {"apply": "add", "expr": [{"const": -1}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]},
            "charisma": {"apply": "add", "expr": [{"const": 3}]}
        },
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["intimidation", "performance"]}]}
        },
        "magic": {
            "magic_source": {"apply": "add", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
            "known_spells": {"apply": "add", "expr": [{"const": ["fear (free 1/day)", "silent image (free 1/day)"]}]},
            "known_cantrips": {"apply": "add", "expr": [{"const": "vicious mockery"}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": ["necrotic", "psychic"]}]},
            "immunities": {"apply": "add", "expr": [{"const": ["poison", "charmed", "poisoned", "frightened"]}]},
            "vulnerabilities": {"apply": "add", "expr": [{"const": "radiant"}]},
            "add_advantage_on": {"apply": "add", "expr": [{"const": "intimidation"}]},
            "add_disadvantage_on": {"apply": "add", "expr": [{"const": "concentration (for maintaining spells)"}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": [
                "incorporeal movement (can move through solid objects as if they're difficult terrain)",
                "wail resonance (once per long rest, emit a wail causing all creatures within 30ft to make a DC 15 constitution saving throw or take 4d6 psychic damage and be frightened for 1 minute; half damage and no fright on successful save)",
                ("darkvision", 60, "ft"),
                ("spectral sense (sense living creatures)", 60, "ft")
            ]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 1.25}]}
        }
    }
}

subtype = {
        "Shell": {
            "other_info": {
                "resistances": {"apply": "add", "expr": [{"const": "force"}]},
                "other_physical_features": {"apply": "add", "expr": [{"const": [
                    "shell recall (free 1/day, grant temporary protection for the next minute: any creature within 10ft suffer the effect of the spell Armor of Agathys at lvl 4, yourself included)"
                ]}]},
                "overall_cr": {"apply": "add", "expr": [{"const": 0.75}]}
            }
        },
        "Lush": {
            "ability_scores": {
                "charisma": {"apply": "add", "expr": [{"const": 1}]}
            },
            "other_info": {
                "resistances": {"apply": "add", "expr": [{"const": "poison"}]},
                "other_physical_features": {"apply": "add", "expr": [{"const": 
                    "lush recall (free 1/day, restore vitality in area for the next minute: any object suffers from mending effect, and every creature heal for 1d6 hp if starts the turn within 10 ft from you, you included)"}]},
                    "overall_cr": {"apply": "add", "expr": [{"const": 0.75}]}
            }
        },
        "Grace": {
            "ability_scores": {
                "wisdom": {"apply": "add", "expr": [{"const": 1}]},
                "constitution": {"apply": "add", "expr": [{"const": 1}]}
            },
            "other_info": {
                "resistances": {"apply": "add", "expr": [{"const": "cold"}]},
                "other_physical_features": {"apply": "add", "expr": [{"const": 
                    "frost aura (willingly standing still (it means: not using movement, actions (except for the dodge action), bonus actions or reactions), can freeze up surroundings, up to freezing water and brittle metal in a 5ft radius, every creature within range that starts the turn there, must make a constitution DC 12 or suffer 4d6 cold damage, half on a success; you also have to perform the saving throw, but taking half the damage on success and none on failure)"}]},
                "overall_cr": {"apply": "add", "expr": [{"const": 0.75}]}
            }
        },
        "Ghost": {
            "core_combat": {
                "hp_dice": {"apply": "subtract", "expr": [{"min": [{"stat": "proficiency_bonus"}, {"const": 3}]}]},
                "initiative": {"apply": "add", "expr": [{"stat": "proficiency_bonus"}]},
                "speed_bonus": {"speed.flying": {"apply": "replace", "expr": [{"const": 30}]}}
            },
            "ability_scores": {
                "strength": {"apply": "add", "expr": [{"const": -3}]},
                "dexterity": {"apply": "add", "expr": [{"const": 2}]},
                "constitution": {"apply": "add", "expr": [{"const": -3}]},
                "intelligence": {"apply": "add", "expr": [{"const": 1}]},
                "wisdom": {"apply": "add", "expr": [{"const": 1}]},
                "charisma": {"apply": "add", "expr": [{"const": 1}]}
            },
            "proficiencies": {
                "armor": {"apply": "replace", "expr": [ArmorType.UNARMORED]}
            },
            "other_info": {
                "resistances": {"apply": "add", "expr": [{"const": ["necrotic", "slashing (nonmagical)", "piercing (nonmagical)", "bludgeoning (nonmagical)"]}]},
                "vulnerabilities": {"apply": "add", "expr": [{"const": "radiant"}]},
                "other_physical_features": {"apply": "add", "expr": [{"const": [
                    "incorporeal movement (can move through objects as if they're difficult terrain)",
                    "cannot wear armor"
                ]}]},
                "overall_cr": {"apply": "add", "expr": [{"const": 0.325}]}
            }
        },
        "Skeleton": {
            "ability_scores": {
                "strength": {"apply": "add", "expr": [{"const": -1}]},
                "dexterity": {"apply": "add", "expr": [{"const": 2}]},
                "constitution": {"apply": "add", "expr": [{"const": -1}]},
                "charisma": {"apply": "add", "expr": [{"const": -1}]}
            },
            "other_info": {
                "resistances": {"apply": "add", "expr": [{"const": "piercing"}]},
                "vulnerabilities": {"apply": "add", "expr": [{"const": "bludgeoning"}]},
                "other_physical_features": {"apply": "add", "expr": [{"const": "does not bleed: critical hits deal 1d6 less damage, min 1"}]},
                "overall_cr": {"apply": "add", "expr": [{"const": 0.25}]}
            }
        },
        "Zombie": {
            "core_combat": {
                "hp": {"apply": "add", "expr": [{"multiply": [{"stat": "constitution_mod"}, {"stat": "level"}]}]},
                "initiative": {"apply": "subtract", "expr": [{"stat": "dexterity_mod"}]},
                "speed_bonus": {"speed.walking": {"apply": "subtract", "expr": [{"const": 5}]}}
            },
            "ability_scores": {
                "strength": {"apply": "add", "expr": [{"const": 1}]},
                "dexterity": {"apply": "add", "expr": [{"const": -2}]},
                "constitution": {"apply": "add", "expr": [{"const": 2}]},
                "intelligence": {"apply": "add", "expr": [{"const": -1}]},
                "charisma": {"apply": "add", "expr": [{"const": -1}]}
            },
            "other_info": {
                "vulnerabilities": {"apply": "add", "expr": [{"const": "fire"}]},
                "other_physical_features": {"apply": "add", "expr": [{"const": 
                    "relentless endurance (first time reduced to 0 hp, drop to 1 instead, once per long rest)"}]},
                    "overall_cr": {"apply": "add", "expr": [{"const": 0.25}]}
            }
        },
        "Cerberian": {
            "ability_scores": {"strength": {"apply": "add", "expr": [{"const": 1}]},
                               "constitution": {"apply": "add", "expr": [{"const": 1}]}},
            "other_info": {
                "other_physical_features": {"apply": "add", "expr": [{"const": 
                    "heat aura (willingly standing still (it means: not using movement, actions (except for the dodge action), bonus actions or reactions), can warm surroundings, up to melting metal in a 5ft radius, every creature within range that starts the turn there, must make a dexterity DC 14 or suffer 4d6 fire damage, half on a success; you also have to perform the saving throw, but taking half the damage on success and none on failure)"}]},
                    "overall_cr": {"apply": "add", "expr": [{"const": 0.75}]}
            }
        },
        "Blood Beat": {
            "ability_scores": {"charisma": {"apply": "add", "expr": [{"const": 2}]}},
            "other_info": {
                "other_physical_features": {"apply": "add", "expr": [{"const": 
                    "blood manipulation (can control blood in a small area and therefore sense its presence, up to 15ft radius: you collect 1 blood charge per successfull slashing or piercing hit up to 10 charges; as an action you can expend every charge to deal 1d4 + 1 force damage with a beam of blood, a number of beams equal to the charges spent; every beam can be directed to the same target or different ones in a 15ft radius)"}]},
                    "overall_cr": {"apply": "add", "expr": [{"const": 0.75}]}
            }
        },
        "Wither": {
            "ability_scores": {"wisdom": {"apply": "add", "expr": [{"const": 1}]},
                               "constitution": {"apply": "add", "expr": [{"const": 1}]}},
            "other_info": {
                "other_physical_features": {"apply": "add", "expr": [{"const": 
                    "life drain (free 1/day, can recall powers to drain life in a area of 10ft radius for one minute: any creature that starts its turn there takes 1d6 necrotic damage and you heal for that amount for each creature in the area)"}]},
                    "overall_cr": {"apply": "add", "expr": [{"const": 0.75}]}
            }
        },
        "Steam": {
            "ability_scores": {
                "constitution": {"apply": "add", "expr": [{"const": 1}]},
                "wisdom": {"apply": "add", "expr": [{"const": 1}]}
            },
            "other_info": {
                "resistances": {"apply": "add", "expr": [{"const": "fire"}]},
                "add_advantage_on": {"apply": "add", "expr": [{"const": "concentration (for maintaining spells)"}]},
                "other_physical_features": {"apply": "add", "expr": [{"const": 
                    "obscuring mist (can lightly obscure a 10ft radius sqare within 60ft once per short rest)"}]},
                    "overall_cr": {"apply": "add", "expr": [{"const": 0.25}]}
            }
        },
        "Dust": {
            "ability_scores": {
                "dexterity": {"apply": "add", "expr": [{"const": 2}]}
            },
            "other_info": {
                "resistances": {"apply": "add", "expr": [{"const": "poison"}]},
                "other_physical_features": {"apply": "add", "expr": [{"const": 
                    "dust cloud body (can impose disadvantage on one ranged (nonmagical) attack against you per turn after after seeing the dice result, as a reaction)"}]},
                    "overall_cr": {"apply": "add", "expr": [{"const": 0.375}]}
            }
        },
        "Smoke": {
            "ability_scores": {
                "dexterity": {"apply": "add", "expr": [{"const": 1}]},
                "charisma": {"apply": "add", "expr": [{"const": 1}]}
            },
            "other_info": {
                "resistances": {"apply": "add", "expr": [{"const": "fire"}]},
                "other_physical_features": {"apply": "add", "expr": [{"const": [
                    "smoky form (can obscure a 5ft radius around self, once per short rest, for 1 minute)",
                    "choking presence (creatures adjacent have disadvantage on perception checks relying on sight)"]}]},
                    "overall_cr": {"apply": "add", "expr": [{"const": 0.25}]}
            }
        },
        "Lava": {
            "ability_scores": {
                "strength": {"apply": "add", "expr": [{"const": 1}]},
                "charisma": {"apply": "add", "expr": [{"const": 1}]}
            },
            "core_combat": {
                "ac": {"apply": "add", "expr": [{"stat": "constitution_mod"}]}
            },
            "proficiencies": {
                "skills": {"apply": "add", "expr": [{"const": "intimidation"}]}
            },
            "other_info": {
                "resistances": {"apply": "add", "expr": [{"const": "fire"}]},
                "overall_cr": {"apply": "add", "expr": [{"const": 0.375}]}
            }
        },
        "Ice": {
            "ability_scores": {
                "dexterity": {"apply": "add", "expr": [{"const": 1}]}
            },
            "other_info": {
                "immunities": {"apply": "add", "expr": [{"const": "cold"}]},
                "vulnerabilities": {"apply": "add", "expr": [{"const": "fire"}]},
                "other_physical_features": {"apply": "add", "expr": [{"const": 
                    "frozen skin (you can spend a reaction when a creature touches you to make them take 2d6 cold damage)"}]},
                "overall_cr": {"apply": "add", "expr": [{"const": 0.375}]}
            }
        },
        "Mud": {
            "ability_scores": {
                "constitution": {"apply": "add", "expr": [{"const": 1}]},
                "strength": {"apply": "add", "expr": [{"const": 1}]}
            },
            "core_combat": {
                "speed_bonus": {"speed.walking": {"apply": "subtract", "expr": [{"const": 10}]}}
            },
            "other_info": {
                "resistances": {"apply": "add", "expr": [{"const": ["poison", "bludgeoning (nonmagical)"]}]},
                "add_advantage_on": {"apply": "add", "expr": [{"const": ["poisoned", "prone"]}]},
                "other_physical_features": {"apply": "add", "expr": [{"const": 
                    "difficult terrain affinity (ignores non-magical difficult terrain)"}]},
                    "overall_cr": {"apply": "add", "expr": [{"const": 0.25}]}
            }
        },
        "Earth": {
            "ability_scores": {
                "strength": {"apply": "add", "expr": [{"const": 1}]}
            },
            "proficiencies": {
                "skills": {"apply": "add", "expr": [{"const": ["animal handling", "nature"]}]}
            },
            "other_info": {
                "resistances": {"apply": "add", "expr": [{"const": "poison"}]},
                "other_physical_features": {"apply": "add", "expr": [{"const": [
                    ("tremorsense", 15, "ft"),
                    ("magnetosense", 60, "ft"),
                    ("electroreception (sense electrical fields)", 30, "ft")]}]},
                    "overall_cr": {"apply": "add", "expr": [{"const": 0.125}]}
            }
        },
        "Wind": {
            "ability_scores": {
                "dexterity": {"apply": "add", "expr": [{"const": 1}]}
            },
            "core_combat": {
                "speed_bonus": {"speed.walking": {"apply": "add", "expr": [{"const": 5}]}}
            },
            "other_info": {
                "resistances": {"apply": "add", "expr": [{"const": "force"}]},
                "vulnerabilities": {"apply": "add", "expr": [{"const": "slashing"}]},
                "other_physical_features": {"apply": "add", "expr": [{"const":
                    ["flickering form (disadvantage on opportunity attacks against you)",
                    "lightweight body (can hover 10ft off the ground)"]}]},
                "overall_cr": {"apply": "add", "expr": [{"const": 0.325}]}
            }
        },
        "Fire": {
            "ability_scores": {
                "charisma": {"apply": "add", "expr": [{"const": 1}]}
            },
            "magic": {
                "magic_source": {"apply": "add", "expr": [{"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}]},
                "known_spells": {"apply": "add", "expr": [{"const": ["heat metal (free 1/day)"]}]},
            },
            "other_info": {
                "immunities": {"apply": "add", "expr": [{"const": "fire"}]},
                "vulnerabilities": {"apply": "add", "expr": [{"const": "cold"}]},
                "other_physical_features": {"apply": "add", "expr": [{"const":
                ["heated body (you illuminate a 5ft radius with bright light and an additional 5ft with dim light)"]}]},
                "overall_cr": {"apply": "add", "expr": [{"const": 0.325}]}
            }
        },
        "Water": {
            "ability_scores": {
                "wisdom": {"apply": "add", "expr": [{"const": 2}]}
            },
            "core_combat": {
                "speed_bonus": {"speed.swimming": {"apply": "replace", "expr": [{"const": 30}]}}
            },
            "other_info": {
                "resistances": {"apply": "add", "expr": [{"const": "cold"}]},
                "add_advantage_on": {"apply": "add", "expr": [{"const": "stealth (if underwater)"}]},
                "other_physical_features": {"apply": "add", "expr": [{"const": [
                    "amphibious (air and water breathing)",
                    ("darkvision", 60, "ft")]}]},
                "overall_cr": {"apply": "add", "expr": [{"const": 0.125}]}
            }
        },
        "Flying Mantis": {
            "core_combat": {
                "speed_bonus": {"speed.flying": {"apply": "replace", "expr": [{"const": 20}]}}
            },
            "ability_scores": {
                "strength": {"apply": "add", "expr": [{"const": 1}]}
            },
            "other_info": {
                "other_physical_features": {"apply": "add", "expr": [{"const": [
                    "acid factory (natural acid secretion, 1d6 acid damage if someone touches it, cannot be spitted)",
                    "natural weapons (sharp forelimbs, 1d6 slashing damage)"]}]},
                "overall_cr": {"apply": "add", "expr": [{"const": 0.325}]}
            }
        },
        "Hornet": {
            "core_combat": {
                "speed_bonus": {"speed.flying": {"apply": "replace", "expr": [{"const": 30}]}}
            },
            "ability_scores": {
                "constitution": {"apply": "add", "expr": [{"const": 1}]}
            },
            "other_info": {
                "other_physical_features": {"apply": "add", "expr": [{"const": [
                    "honey production (can produce 2 silver worth of honey per day; more of it makes you suffer 1 exhaustion level for each silver of honey you produce)",
                    "natural stinger (1d4 piercing + poisoned effect (con saving throw DC 14))",
                    ("electroreception (sense electrical fields)", 15, "ft")]}]},
                "overall_cr": {"apply": "add", "expr": [{"const": 0.325}]}
            }
        },
        "Bumblebee": {
            "core_combat": {
                "speed_bonus": {"speed.flying": {"apply": "replace", "expr": [{"const": 25}]}}
            },
            "ability_scores": {
                "constitution": {"apply": "add", "expr": [{"const": 2}]}
            },
            "other_info": {
                "resistances": {"apply": "add", "expr": [{"const": "bludgeoning"}]},
                "other_physical_features": {"apply": "add", "expr": [{"const": [
                    "honey production (can produce 2 silver worth of honey per day; more of it makes you suffer 1 exhaustion level for each silver of honey you produce)", 
                    "natural stinger (1d4 piercing + poisoned effect (con saving throw DC 14); after using it you immediately drop to 0 HP on a failed con saving throw DC 14)",
                    ("electroreception (sense electrical fields)", 15, "ft")
                ]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.25}]}
            }
        },
        "Fly": {
            "core_combat": {
                "speed_bonus": {"speed.flying": {"apply": "replace", "expr": [{"const": 35}]}},
                "size": {"apply": "replace", "expr": [{"const": Size.SMALL}]}
            },
            "ability_scores": {
                "dexterity": {"apply": "add", "expr": [{"const": 2}]}
            },
            "other_info": {
                "add_advantage_on": {"apply": "add", "expr": [{"const": 
                    "dexterity saving throws"}]},
                "overall_cr": {"apply": "add", "expr": [{"const": 0.375}]}
            }
        },
        "Cockroacher": {
            "ability_scores": {
                "constitution": {"apply": "add", "expr": [{"const": 2}]}
            },
            "other_info": {
                "resistances": {"apply": "add", "expr": [{"const": "poison"}]},
                "add_advantage_on": {"apply": "add", "expr": [{"const": "death effects"}]},
                "other_physical_features": {"apply": "add", "expr": [{"const": [
                    "glider master (can glide up to 20ft)",
                    "extreme survivability (once per long rest, when drops to 0 hp he can drop to 1 hp instead)"]}]},
                "overall_cr": {"apply": "add", "expr": [{"const": 0.375}]}
            }
        },
        "Antsyote": {
            "core_combat": {
                "ac": {"apply": "add", "expr": [{"stat": "constitution_mod"}]}
            },
            "ability_scores": {
                "strength": {"apply": "add", "expr": [{"const": 2}]}
            },
            "other_info": {
                "other_physical_features": {"apply": "add", "expr": [{"const": 
                    "used to pact tacktics (advantage on ability checks when allies are in sight or in 10ft of distance)"}]},
                "overall_cr": {"apply": "add", "expr": [{"const": 0.5}]}
            }
        },
        "Ladybudger": {
            "core_combat": {
                "speed_bonus": {"speed.flying": {"apply": "replace", "expr": [{"const": 20}]}}
            },
            "ability_scores": {
                "constitution": {"apply": "add", "expr": [{"const": 1}]},
                "wisdom": {"apply": "add", "expr": [{"const": 1}]}
            },
            "other_info": {
                "resistances": {"apply": "add", "expr": [{"const": "poison"}]},
                "other_physical_features": {"apply": "add", "expr": [{"const": [
                    "aposematic coloration (bright warning colors)",
                    "defensive secretions (creatures that grapple you have disadvantage on ability checks)",
                    "fortune symbol (once per day, you can reroll a failed saving throw for yourself or an ally within 10ft)",
                    ("electrosense (can sense electric fields)", 30, "ft")]}]},
                "overall_cr": {"apply": "add", "expr": [{"const": 0.375}]}
            }
        },
        "Mothyel": {
            "core_combat": {
                "speed_bonus": {"speed.flying": {"apply": "add", "expr": [{"const": 35}]}}
            },
            "ability_scores": {
                "dexterity": {"apply": "add", "expr": [{"const": 1}]},
                "charisma": {"apply": "add", "expr": [{"const": 1}]}
            },
            "other_info": {
                "add_disadvantage_on": {"apply": "add", "expr": [{"const": ["perception (sight, under direct sunlight)", "attack rolls (if sight is needed under direct sunlight)"]}]},
                "other_physical_features": {"apply": "add", "expr": [{"const": [
                    "nocturnal affinity (advantage on perception checks in dim light or darkness relying on sight)",
                    "powdered wings (can use an action and shed scales to automatically escape grapples once per short rest)",
                    ("thermal vision", 30, "ft")]}]},
                "overall_cr": {"apply": "add", "expr": [{"const": 0.325}]}
            }
        },
        "Bebeesner": {
            "ability_scores": {
                "dexterity": {"apply": "add", "expr": [{"const": 2}]}
            },
            "core_combat": {
                "speed_bonus": {"speed.walking": {"apply": "add", "expr": [{"const": 5}]}, "speed.climbing": {"apply": "replace", "expr": [{"const": 25}]}},
                "size": {"apply": "replace", "expr": [{"const": Size.SMALL}]}
            },
            "other_info": {
                "overall_cr": {"apply": "add", "expr": [{"const": 0.125}]}
            }
        },
        "Dawg": {
            "ability_scores": {
                "strength": {"apply": "add", "expr": [{"const": 1}]},
                "charisma": {"apply": "add", "expr": [{"const": 1}]}
            },
            "proficiencies": {
                "skills": {"apply": "add", "expr": [{"const": "athletics"}]}
            },
            "other_info": {
                "other_physical_features": {"apply": "add", "expr": [{"const": [
                    "canine loyalty (advantage on saving throws against being frightened when an ally is within 10ft)",
                    "playful demeanor (advantage on charisma checks when interacting with children and animals)",
                    "keen smell (advantage on perception checks that rely on smell)"
                ]}]},
                "overall_cr": {"apply": "add", "expr": [{"const": 0.125}]}
            }
        },
        "Crimson Devil": {
            "ability_scores": {
                "strength": {"apply": "add", "expr": [{"const": 1}]},
                "charisma": {"apply": "add", "expr": [{"const": 2}]}
            },
            "proficiencies": {
                "skills": {"apply": "add", "expr": [{"const": "intimidation"}]}
            },
            "other_info": {
                "add_advantage_on": {"apply": "add", "expr": [{"const": "death effects"}]},
                "other_physical_features": {"apply": "add", "expr": [{"const": 
                    "natural weapons (small horns, 1d4 piercing damage, light, versatile)"
                }]},
                "overall_cr": {"apply": "add", "expr": [{"const": 0.125}]}
            }
        },
        "Light Blue Devil": {
            "ability_scores": {
                "wisdom": {"apply": "add", "expr": [{"const": 2}]},
                "charisma": {"apply": "add", "expr": [{"const": 1}]}
            },
            "proficiencies": {
                "skills": {"apply": "add", "expr": [{"const": "insight"}]}
            },
            "other_info": {
                "add_advantage_on": {"apply": "add", "expr": [{"const": "death effects"}]},
                "other_physical_features": {"apply": "add", "expr": [{"const": 
                    "natural weapons (small horns, 1d4 piercing damage, light, versatile)"}]},
                "overall_cr": {"apply": "add", "expr": [{"const": 0.125}]}
            }
        },
        "Jaguarfolk": {
            "ability_scores": {
                "strength": {"apply": "add", "expr": [{"const": 2}]},
                "dexterity": {"apply": "add", "expr": [{"const": 1}]}
            },
            "core_combat": {
                "speed_bonus": {"speed.walking": {"apply": "add", "expr": [{"const": 5}]},
                                "speed.climbing": {"apply": "replace", "expr": [{"const": 30}]},
                                "speed.swimming": {"apply": "replace", "expr": [{"const": 25}]}}
            },
            "other_info": {
                "other_physical_features": {"apply": "add", "expr": [{"const": [
                    "powerful build (carries/pushes as one size larger)",
                    "predatory instincts (advantage on perception and survival checks related to hunting/tracking)",
                    "silent movement (footsteps don't produce noise)"
                ]}]},
                "overall_cr": {"apply": "add", "expr": [{"const": 0.25}]}
            }
        },
        "Onicronimb": {
            "ability_scores": {
                "dexterity": {"apply": "add", "expr": [{"const": 2}]},
                "constitution": {"apply": "add", "expr": [{"const": 1}]}
            },
            "other_info": {
                "resistances": {"apply": "add", "expr": [{"const": ["cold", "fire"]}]},
                "other_physical_features": {"apply": "add", "expr": [{"const": [
                    "jumping spider heritage (can jump up to 30ft horizontally and 15ft vertically)",
                    "wall-climbing (can climb difficult surfaces, including upside down on ceilings, without needing to make an ability check)"
                ]}]},
                "overall_cr": {"apply": "add", "expr": [{"const": 0.25}]}
            }
        },
        "Octolen": {
            "ability_scores": {
                "constitution": {"apply": "add", "expr": [{"const": 2}]},
                "intelligence": {"apply": "add", "expr": [{"const": 1}]}
            },
            "other_info": {
                "other_physical_features": {"apply": "add", "expr": [{"const": [
                    "tentacled lower body (can use tentacles for manipulation and movement (not attack action), for 8 limbs total)",
                    "amphibious (breaths air and water)",
                    "ink secretion (can release ink to obscure vision in a 10ft radius once per short rest)"
                ]}]},
                "overall_cr": {"apply": "add", "expr": [{"const": 0.125}]}
            }
        },
        "Browish": {
            "core_combat": {
                "ac": {"apply": "add", "expr": [{"const": 2}]},
                "size": {"apply": "replace", "expr": [{"const": Size.LARGE}]}
            },
            "ability_scores": {
                "strength": {"apply": "add", "expr": [{"const": 2}]},
                "constitution": {"apply": "add", "expr": [{"const": 1}]}
            },
            "other_info": {
                "resistances": {"apply": "add", "expr": [{"const": "cold"}]},
                "overall_cr": {"apply": "add", "expr": [{"const": 0.25}]}
            }
        },
        "Skullywag": {
            "ability_scores": {
                "dexterity": {"apply": "add", "expr": [{"const": 1}]},
                "charisma": {"apply": "add", "expr": [{"const": 1}]}
            },
            "proficiencies": {
                "skills": {"apply": "add", "expr": [{"const": ["performance", "sleight of hand"]}]},
                "tools": {"apply": "add", "expr": [{"const": "disguise kit"}]},
                "armors": {"apply": "replace", "expr": [{"max": [{"const": ArmorType.LIGHT}, {"stat": "armors"}]}]}
            },
            "other_info": {
                "other_physical_features": {"apply": "add", "expr": [{"const": [
                    "nimble escape (can take the disengage or hide action as a bonus action on each of its turns)"]}]},
                "overall_cr": {"apply": "add", "expr": [{"const": 0.25}]}
            }
        },
        "Other": {
            "ability_scores": {
                "constitution": {"apply": "add", "expr": [{"const": 1}]}
            },
            "proficiencies": {
                "weapons": {"apply": "add", "expr": [{"rd_choice": random_weapon_list}]},
                "skills": {"apply": "add", "expr": [{"rd_choice": random_skill_list}]}
            },
            "other_info": {
                "overall_cr": {"apply": "add", "expr": [{"const": 0.0625}]}
            }
        }
    }

age_category = { # thoose modifiers are flat modifications to the already existing base stats
        "child": {
            "core_combat": {
                "speed_bonus": {"speed.walking": {"apply": "subtract", "expr": [{"const": 5}]},
                                "speed.flying": {"apply": "subtract", "expr": [{"const": 5}]},
                                "speed.climbing": {"apply": "subtract", "expr": [{"const": 10}]}
                                }, #it's going to be added to the computed speeds
                "size": {"apply": "replace", "expr": [{"add": [{"stat": "size"}, {"const": -1}]}]}
            },
            "ability_scores": {
                "strength": {"apply": "subtract", "expr": [{"const": 4}]},
                "dexterity": {"apply": "subtract", "expr": [{"const": 4}]},
                "constitution": {"apply": "subtract", "expr": [{"const": 4}]},
                "intelligence": {"apply": "subtract", "expr": [{"const": 4}]},
                "wisdom": {"apply": "subtract", "expr": [{"const": 2}]},
                "charisma": {"apply": "add", "expr": [{"const": 4}]}
            },
            "proficiencies": {
                "weapons": {"apply": "multiply", "expr": [{"const": simple_weapon_list}]}, # Multipling two lists means taking only the values that appears in both, Dividing two lists means taking only the values that are exlusive of one of the two list (in this case the two lists that are being multiplied are the simple_weapon_list and thealready existing weapon proficiencies)
                "armors": {"apply": "replace", "expr": [{"const": ArmorType.UNARMORED}]},
                "tools": {"apply": "replace", "expr": [{"rd_choice": [{"stat": "tools"}]}, {"rd_choice": [{"stat": "tools"}]}]} # it aims to reduce the number of proficiencies capping them at two
            },
            "other_info": {
                "overall_cr": {"apply": "subtract", "expr": [{"const": 0.25}]}
            }
        },
        "teen": {
            "ability_scores": {
                "strength": {"apply": "subtract", "expr": [{"const": 2}]},
                "dexterity": {"apply": "subtract", "expr": [{"const": 1}]},
                "constitution": {"apply": "subtract", "expr": [{"const": 2}]},
                "intelligence": {"apply": "subtract", "expr": [{"const": 1}]},
                "charisma": {"apply": "add", "expr": [{"const": 2}]}
            },
            "proficiencies": {
                "weapons": {"apply": "multiply", "expr": [{"const": simple_weapon_list}]}, # Multipling two lists means taking only the values that appears in both, Dividing two lists means taking only the values that are exlusive of one of the two list (in this case the two lists that are being multiplied are the simple_weapon_list and thealready existing weapon proficiencies)
                "armors": {"apply": "replace", "expr": [{"min": [{"stat": "armors"}, {"const": ArmorType.LIGHT}]}]},
                "tools": {"apply": "replace", "expr": [{"rd_choice": [{"stat": "tools"}]}, {"rd_choice": [{"stat": "tools"}]}, {"rd_choice": [{"stat": "tools"}]}]} # it aims to reduce the number of proficiencies capping them at three
            },
            "other_info": {
                "overall_cr": {"apply": "subtract", "expr": [{"const": 0.125}]}
            }
        },
        "adult": {},
        "middle-aged": {
            "core_combat": {
                "speed_bonus": {"speed.climbing": {"apply": "subtract", "expr": [{"const": 5}]}
                                }, #it's going to be added to the computed speeds
            },
            "ability_scores": {
                "wisdom": {"apply": "add", "expr": [{"const": 1}]}
            }
        },
        "elderly": {
            "core_combat": {
                "speed_bonus": {"speed.walking": {"apply": "subtract", "expr": [{"const": 5}]},
                                "speed.flying": {"apply": "subtract", "expr": [{"const": 5}]},
                                "speed.climbing": {"apply": "subtract", "expr": [{"const": 10}]}
                                }, #it's going to be added to the computed speeds
            },
            "ability_scores": {
                "strength": {"apply": "subtract", "expr": [{"const": 3}]},
                "dexterity": {"apply": "subtract", "expr": [{"const": 3}]},
                "constitution": {"apply": "subtract", "expr": [{"const": 5}]},
                "intelligence": {"apply": "subtract", "expr": [{"const": 1}]},
                "wisdom": {"apply": "subtract", "expr": [{"const": 3}]},
                "charisma": {"apply": "add", "expr": [{"const": 2}]}
            },
            "other_info": {
                "overall_cr": {"apply": "subtract", "expr": [{"const": 0.125}]}
            }
        }
    }


jobs = { #Monarch contains the max possible template for occupations
    "Monarch": {
        "core_combat": {
            "hp": {"apply": "add", "expr": [{"const": 0}]},
            "ac": {"apply": "add", "expr": [{"const": 0}]},
            "initiative": {"apply": "add", "expr": [{"const": 0}]},
            "speed_bonus": {"speed.walking": {"apply": "add", "expr": [{"const": 0}]}}
        },
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 0}]},
            "dexterity": {"apply": "add", "expr": [{"const": 0}]},
            "constitution": {"apply": "add", "expr": [{"const": 0}]},
            "intelligence": {"apply": "add", "expr": [{"const": 0}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]},
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["longsword","shortsword","longbow","shortbow"]}, {"rd_choice": martial_weapon_list}]},
            "armors": {"apply": "replace", "expr": [{"max": [{"const": ArmorType.LIGHT}, {"stat": "armors"}]}]},
            "tools": {"apply": "add", "expr": [{"rd_choice": [{"rd_choice": [board_games_list, musical_instrument_list]}]},
                                                {"rd_choice": [{"rd_choice": [board_games_list, musical_instrument_list]}]}]},
            "skills": {"apply": "add", "expr": []},
            "saving_throws": {"apply": "add", "expr": [{"const": ["charisma"]}]}
        },
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"max": [{"const": MagicSource.NONE}, {"stat": "magic_source"}]}]},
            "spellcasting_ability": {"apply": "replace", "expr": [{"stat": "spellcasting_ability"}]},
            "spell_slots": {"spell_slots.1": {"apply": "add", "expr": [{"const": 0}]},
                            "spell_slots.2": {"apply": "add", "expr": [{"const": 0}]}},
            "known_spells": {"apply": "add", "expr": [{"const": []}]},
            "known_cantrips": {"apply": "replace", "expr": [{"stat": "known_cantrips"}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"const": []}]},
            "immunities": {"apply": "add", "expr": [{"const": []}]},
            "vulnerabilities": {"apply": "add", "expr": [{"const": []}]},
            "add_advantage_on": {"apply": "add", "expr": [{"const": []}]},
            "add_disadvantage_on": {"apply": "add", "expr": [{"const": []}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": []}]},
            "equipment": {"apply": "add", "expr": [{"rd_choice": [{"stat": "weapons"}, {"rd_choice": [{"stat": "tools"}]}, {"const": "royal regalia (crown, scepter, royal robes)"}, {"const": "longsword"}]}]}
        }
    },
    "Prince/Princess": {
        "ability_scores": {
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["longsword","shortsword","longbow","shortbow"]}, {"rd_choice": martial_weapon_list}]},
            "armors": {"apply": "replace", "expr": [{"max": [{"const": ArmorType.LIGHT}, {"stat": "armors"}]}]},
            "tools": {"apply": "add", "expr": [{"rd_choice": [{"rd_choice": [board_games_list, musical_instrument_list]}]},
                                               {"rd_choice": [{"rd_choice": [board_games_list, musical_instrument_list]}]}]},
            "saving_throws": {"apply": "add", "expr": [{"const": ["charisma"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"rd_choice": [{"stat": "weapons"}, {"rd_choice": [{"stat": "tools"}]}, {"const": "royal regalia (crown, scepter, royal robes)"}]}]}
        }
    },
    "High Diplomat": {
        "ability_scores": {
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"rd_choice": random_weapon_list}]},
            "tools": {"apply": "add", "expr": [{"rd_choice": [{"rd_choice": [board_games_list, musical_instrument_list, random_toolkit_list]}]}]},
            "skills": {"apply": "add", "expr": ["deception"]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"rd_choice": [{"stat": "weapons"}, {"rd_choice": [{"stat": "tools"}]}]}]}
        }
    },
    "Chancelor": {
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"rd_choice": random_weapon_list}]},
            "tools": {"apply": "add", "expr": [{"rd_choice": [{"rd_choice": [board_games_list, musical_instrument_list]}]}, {"rd_choice": random_toolkit_list}]},
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"rd_choice": [{"stat": "weapons"}, {"rd_choice": [{"stat": "tools"}]}, {"rd_choice": ["rapier", "lonsword"]}]}]}
        }
    },
    "Chamberlain": {
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"rd_choice": random_weapon_list}]},
            "tools": {"apply": "add", "expr": [{"rd_choice": [{"rd_choice": [board_games_list, musical_instrument_list]}]}, {"rd_choice": random_toolkit_list}]},
            "skills": {"apply": "add", "expr": [{"rd_choice": random_skill_list}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"rd_choice": [{"stat": "weapons"}, {"rd_choice": [{"stat": "tools"}]}, {"rd_choice": [{"stat": "tools"}]}]}]}
        }
    },
    "General": {
        "core_combat": {
            "ac": {"apply": "add", "expr": [{"stat": "constitution_mod"}]},
            "initiative": {"apply": "add", "expr": [{"stat": "dexterity_mod"}]}
        },
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 1}]},
            "dexterity": {"apply": "add", "expr": [{"const": 1}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]},
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["longsword","shortsword","longbow","shortbow"]}, {"rd_choice": martial_weapon_list}, {"rd_choice": random_weapon_list}]},
            "armors": {"apply": "replace", "expr": [{"max": [{"const": ArmorType.LIGHT}, {"stat": "armors"}]}]},
            "tools": {"apply": "add", "expr": [{"rd_choice": [{"rd_choice": [board_games_list, musical_instrument_list, random_toolkit_list]}]}]},
            "skills": {"apply": "add", "expr": [{"const": "persuasion"}, {"rd_choice": random_skill_list}]},
            "saving_throws": {"apply": "add", "expr": [{"const": ["constitution"]}]}
        },
        "other_info": {
            "resistances": {"apply": "add", "expr": [{"rd_choice": ["slashing", "piercing", "bludgeoning", "force"]}]},
            "equipment": {"apply": "add", "expr": [{"rd_choice": [{"stat": "weapons"}, {"rd_choice": [{"stat": "tools"}]}, {"const": ["longsword","shortsword"]}, {"rd_choice": ["longbow","shortbow"]}, {"multiply": [{"const": 6}, {"const": "javelin"}]}, {"multiply": [{"const": 20}, {"const": "arrow"}]}]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 1.25}]}
        }
    },
    "High Priest": {
        "ability_scores": {
            "wisdom": {"apply": "add", "expr": [{"const": 2}]},
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"rd_choice": random_weapon_list}]},
            "armors": {"apply": "replace", "expr": [{"max": [{"const": ArmorType.LIGHT}, {"stat": "armors"}]}]},
            "tools": {"apply": "add", "expr": [{"rd_choice": [{"rd_choice": [musical_instrument_list, "healer's kit"]}]}]},
            "skills": {"apply": "add", "expr": [{"const": "religion"}, {"rd_choice": random_skill_list}]},
            "saving_throws": {"apply": "add", "expr": [{"const": ["wisdom"]}]}
        },
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"const": MagicSource.LEARNED}]},
            "spellcasting_ability": {"apply": "replace", "expr": [{"const": "wisdom"}]},
            "spell_slots": {
                "spell_slots.1": {"apply": "add", "expr": [{"rd_choice": [3, 4, 4, 5]}]},
                "spell_slots.2": {"apply": "add", "expr": [{"rd_choice": [{"max": [{"add": [{"stat": "spell_slots.1"}, -1]}, {"const": 0}]},
                                                                          {"max": [{"add": [{"stat": "spell_slots.1"}, -2]}, {"const": 0}]}]
                                                                          }]},
                "spell_slots.3": {"apply": "add", "expr": [{"rd_choice": [{"stat": "spell_slots.2"},
                                                                          {"max": [{"add": [{"stat": "spell_slots.2"}, -1]}, {"const": 0}]},
                                                                          {"divide": [{"stat": "spell_slots.2"}, 2]}]
                                                                          }]},
                "spell_slots.4": {"apply": "add", "expr": [{"rd_choice": [{"stat": "spell_slots.3"},
                                                                          {"max": [{"add": [{"stat": "spell_slots.3"}, -1]}, {"const": 0}]},
                                                                          {"divide": [{"stat": "spell_slots.3"}, 2]}]
                                                                          }]},
                "spell_slots.5": {"apply": "add", "expr": [{"rd_choice": [{"max": [{"add": [{"stat": "spell_slots.4"}, -1]}, {"const": 0}]},
                                                                          {"divide": [{"stat": "spell_slots.4"}, 2]}]
                                                                          }]},
                "spell_slots.6": {"apply": "add", "expr": [{"rd_choice": [{"max": [{"add": [{"stat": "spell_slots.5"}, -1]}, {"const": 0}]},
                                                                          {"divide": [{"stat": "spell_slots.5"}, 2]}]
                                                                          }]},
                "spell_slots.7": {"apply": "add", "expr": [{"rd_choice": [{"stat": "spell_slots.6"},
                                                                          {"max": [{"add": [{"stat": "spell_slots.6"}, -1]}, {"const": 0}]},
                                                                          {"divide": [{"stat": "spell_slots.6"}, 2]}]
                                                                          }]},
                "spell_slots.8": {"apply": "add", "expr": [{"rd_choice": [{"stat": "spell_slots.7"},
                                                                          {"divide": [{"stat": "spell_slots.7"}, 2]}]
                                                                          }]},
                "spell_slots.9": {"apply": "add", "expr": [{"rd_choice": [{"stat": "spell_slots.8"},
                                                                          {"divide": [{"stat": "spell_slots.8"}, 2]}]
                                                                          }]}
            },
            "known_spells": {"apply": "add", "expr": [{"rd_choice": [{"multiply": [cleric_spell_list, first_level_spell]}]}, {"rd_choice": [{"multiply": [cleric_spell_list, second_level_spell]}]}, {"rd_choice": cleric_spell_list}, {"rd_choice": cleric_spell_list}, {"rd_choice": cleric_spell_list}]},
            "known_cantrips": {"apply": "add", "expr": [{"rd_choice": cleric_cantrip_list}, {"rd_choice": cleric_cantrip_list}, {"rd_choice": cleric_cantrip_list}, {"rd_choice": cleric_cantrip_list}, {"rd_choice": cleric_cantrip_list}]}
        },
        "other_info": {
            "add_advantage_on": {"apply": "add", "expr": [{"const": ["religion"]}]},
            "equipment": {"apply": "add", "expr": [{"rd_choice": [{"stat": "weapons"}, {"const": "holy symbol"}, {"const": "ceremonial robes"}, {"rd_choice": [{"stat": "tools"}]}]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 1.00},
                                        {"multiply": [{"stat": "spell_slots.1"}, 0.03125]},
                                        {"multiply": [{"stat": "spell_slots.2"}, 0.0625]},
                                        {"multiply": [{"stat": "spell_slots.3"}, 0.5]},
                                        {"multiply": [{"stat": "spell_slots.4"}, 0.125]},
                                        {"multiply": [{"stat": "spell_slots.5"}, 0.25]},
                                        {"multiply": [{"stat": "spell_slots.6"}, 0.375]},
                                        {"multiply": [{"stat": "spell_slots.7"}, 0.5]},
                                        {"multiply": [{"stat": "spell_slots.8"}, 0.75]},
                                        {"multiply": [{"stat": "spell_slots.9"}, 1]}
                                        ]}
        }
    },
    "Royal Advisor": {
        "ability_scores": {
            "intelligence": {"apply": "add", "expr": [{"const": 1}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"rd_choice": random_weapon_list}]},
            "tools": {"apply": "add", "expr": [{"rd_choice": [{"rd_choice": [board_games_list, random_toolkit_list]}]}]},
            "skills": {"apply": "add", "expr": [{"const": "insight"}, {"rd_choice": random_skill_list}]},
            "saving_throws": {"apply": "add", "expr": [{"const": ["intelligence"]}]}
        },
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"max": [{"const": MagicSource.LEARNED}, {"stat": "magic_source"}]}]},
            "spellcasting_ability": {"apply": "replace", "expr": [{"rd_choice": ["intelligence", "wisdom"]}]},
            "spell_slots": {
                "spell_slots.1": {"apply": "add", "expr": [{"const": 1}]}
            },
            "known_spells": {"apply": "add", "expr": [{"rd_choice": [{"multiply": [wizard_spell_list, first_level_spell]}]}]},
            "known_cantrips": {"apply": "add", "expr": [{"rd_choice": wizard_cantrip_list}]}
        },
        "other_info": {
            "add_advantage_on": {"apply": "add", "expr": [{"const": ["insight"]}]},
            "equipment": {"apply": "add", "expr": [{"rd_choice": [{"stat": "weapons"}, {"const": "scrolls and documents"}, {"rd_choice": [{"stat": "tools"}]}]}]},
            "overall_cr": {"appkly": "add", "expr": [{"const": 0.5}]}
        }
    },

    "Lord/Lady": {
        "ability_scores": {
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"rd_choice": random_weapon_list}]},
            "tools": {"apply": "add", "expr": [{"rd_choice": [{"rd_choice": [board_games_list, musical_instrument_list]}]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"const": ["fine clothes", "signet ring"]}]}
        }
    },
    "Knight": {
        "core_combat": {
            "ac": {"apply": "add", "expr": [{"stat": "constitution_mod"}]},
            "initiative": {"apply": "add", "expr": [{"stat": "dexterity_mod"}]}
        },
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 1}]},
            "constitution": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["longsword","lance","shield"]}, {"rd_choice": martial_weapon_list}]},
            "armors": {"apply": "replace", "expr": [{"max": [{"const": ArmorType.MEDIUM}, {"stat": "armors"}]}]},
            "saving_throws": {"apply": "add", "expr": [{"const": ["strength"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"const": ["longsword", "shield", "lance"]}, {"rd_choice": random_weapon_list}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": ["action surge (can make a second attack as part of an attack action)",
                                                                            "mounted combatant (has advantage to hit unmounted creatures)"]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 1.5}]}
        }
    },
    "Merchant Lord": {
        "ability_scores": {
            "charisma": {"apply": "add", "expr": [{"const": 1}]},
            "intelligence": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"rd_choice": random_toolkit_list}]},
            "skills": {"apply": "add", "expr": [{"const": ["persuasion"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"const": ["ledger", "fine clothes"]}, {"rd_choice": [{"stat": "tools"}]}]}
        }
    },
    "Politician": {
        "ability_scores": {
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["persuasion", "deception"]}]}
        }
    },
    "Judge": {
        "ability_scores": {
            "wisdom": {"apply": "add", "expr": [{"const": 1}]},
            "intelligence": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["insight"]}]},
            "saving_throws": {"apply": "add", "expr": [{"const": ["wisdom"]}]}
        }
    },
    "Guildmaster": {
        "ability_scores": {
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"rd_choice": random_toolkit_list}]},
            "skills": {"apply": "add", "expr": [{"const": ["persuasion"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"const": ["ledger", "guild seal"]}, {"rd_choice": [{"stat": "tools"}]}]}
        }
    },
    "Cleric/Bishop": {
        "ability_scores": {
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["religion"]}]},
            "saving_throws": {"apply": "add", "expr": [{"const": ["wisdom"]}]}
        },
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"const": MagicSource.LEARNED}]},
            "spellcasting_ability": {"apply": "replace", "expr": [{"const": "wisdom"}]},
            "spell_slots": {
                "spell_slots.1": {"apply": "add", "expr": [{"const": 3}]},
                "spell_slots.2": {"apply": "add", "expr": [{"const": 1}]}
            },
            "known_spells": {"apply": "add", "expr": [{"rd_choice": [{"multiply": [cleric_spell_list, first_level_spell]}]}, {"rd_choice": [{"multiply": [cleric_spell_list, first_level_spell]}]}, {"rd_choice": [{"multiply": [cleric_spell_list, second_level_spell]}]}]},
            "known_cantrips": {"apply": "add", "expr": [{"rd_choice": cleric_cantrip_list}]}
        },
        "other_info": {
            "overall_cr": {"apply": "add", "expr": [{"const": 0.5},
                                        {"multiply": [{"stat": "spell_slots.1"}, 0.03125]},
                                        {"multiply": [{"stat": "spell_slots.2"}, 0.0625]}
                                    ]
                                }
        }
    },
    "Temple Keeper": {
        "ability_scores": {
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["religion"]}]}
        }
    },
    "Archmage": {
        "ability_scores": {
            "intelligence": {"apply": "add", "expr": [{"const": 2}]}
        },
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"const": MagicSource.LEARNED}]},
            "spellcasting_ability": {"apply": "replace", "expr": [{"const": "intelligence"}]},
            "spell_slots": {
                "spell_slots.1": {"apply": "add", "expr": [{"rd_choice": [4, 5, 5, 6]}]},
                "spell_slots.2": {"apply": "add", "expr": [{"rd_choice": [{"max": [{"add": [{"stat": "spell_slots.1"}, -1]}, {"const": 0}]},
                                                                          {"max": [{"add": [{"stat": "spell_slots.1"}, -2]}, {"const": 0}]}]
                                                                          }]},
                "spell_slots.3": {"apply": "add", "expr": [{"rd_choice": [{"stat": "spell_slots.2"},
                                                                          {"max": [{"add": [{"stat": "spell_slots.2"}, -1]}, {"const": 0}]},
                                                                          {"divide": [{"stat": "spell_slots.2"}, 2]}]
                                                                          }]},
                "spell_slots.4": {"apply": "add", "expr": [{"rd_choice": [{"stat": "spell_slots.3"},
                                                                          {"max": [{"add": [{"stat": "spell_slots.3"}, -1]}, {"const": 0}]},
                                                                          {"divide": [{"stat": "spell_slots.3"}, 2]}]
                                                                          }]},
                "spell_slots.5": {"apply": "add", "expr": [{"rd_choice": [{"max": [{"add": [{"stat": "spell_slots.4"}, -1]}, {"const": 0}]},
                                                                          {"divide": [{"stat": "spell_slots.4"}, 2]}]
                                                                          }]},
                "spell_slots.6": {"apply": "add", "expr": [{"rd_choice": [{"max": [{"add": [{"stat": "spell_slots.5"}, -1]}, {"const": 0}]},
                                                                          {"divide": [{"stat": "spell_slots.5"}, 2]}]
                                                                          }]},
                "spell_slots.7": {"apply": "add", "expr": [{"rd_choice": [{"stat": "spell_slots.6"},
                                                                          {"max": [{"add": [{"stat": "spell_slots.6"}, -1]}, {"const": 0}]},
                                                                          {"divide": [{"stat": "spell_slots.6"}, 2]}]
                                                                          }]},
                "spell_slots.8": {"apply": "add", "expr": [{"rd_choice": [{"stat": "spell_slots.7"},
                                                                          {"divide": [{"stat": "spell_slots.7"}, 2]}]
                                                                          }]},
                "spell_slots.9": {"apply": "add", "expr": [{"rd_choice": [{"stat": "spell_slots.8"},
                                                                          {"divide": [{"stat": "spell_slots.8"}, 2]}]
                                                                          }]}
            },
            "known_spells": {"apply": "add", "expr": [{"rd_choice": wizard_spell_list}, {"rd_choice": wizard_spell_list}, {"rd_choice": wizard_spell_list}, {"rd_choice": wizard_spell_list}, {"rd_choice": wizard_spell_list}, {"rd_choice": wizard_spell_list}, {"rd_choice": wizard_spell_list}, {"rd_choice": wizard_spell_list}, {"rd_choice": wizard_spell_list}, {"rd_choice": wizard_spell_list}]},
            "known_cantrips": {"apply": "add", "expr": [{"rd_choice": wizard_cantrip_list}, {"rd_choice": wizard_cantrip_list}, {"rd_choice": wizard_cantrip_list}, {"rd_choice": wizard_cantrip_list}]}
        },
        "other_info": {
            "add_advantage_on": {"apply": "add", "expr": [{"const": ["arcana"]}]},
            "equipment": {"apply": "add", "expr": [{"const": ["spellbook"]}, {"rd_choice": [{"stat": "weapons"}, {"rd_choice": [{"stat": "tools"}]}]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 1.25},
                                        {"multiply": [{"stat": "spell_slots.1"}, 0.03125]},
                                        {"multiply": [{"stat": "spell_slots.2"}, 0.0625]},
                                        {"multiply": [{"stat": "spell_slots.3"}, 0.5]},
                                        {"multiply": [{"stat": "spell_slots.4"}, 0.125]},
                                        {"multiply": [{"stat": "spell_slots.5"}, 0.25]},
                                        {"multiply": [{"stat": "spell_slots.6"}, 0.375]},
                                        {"multiply": [{"stat": "spell_slots.7"}, 0.5]},
                                        {"multiply": [{"stat": "spell_slots.8"}, 0.75]},
                                        {"multiply": [{"stat": "spell_slots.9"}, 1]}
                                        ]}
        }
    },
    "Architect": {
        "ability_scores": {
            "intelligence": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"rd_choice": random_toolkit_list}, {"const": ["architect's tools"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"const": ["architect's tools"]}, {"rd_choice": [{"stat": "tools"}]}]}
        }
    },
    "Engineer": {
        "ability_scores": {
            "intelligence": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"rd_choice": random_toolkit_list}, {"const": ["tinker's tools"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"const": ["tinker's tools"]}, {"rd_choice": [{"stat": "tools"}]}]}
        }
    },
    "Historian": {
        "ability_scores": {
            "intelligence": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["history"]}]}
        }
    },
    "Cartographer": {
        "ability_scores": {
            "intelligence": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"const": ["cartographer's tools"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"const": ["cartographer's tools"]}, {"rd_choice": [{"stat": "tools"}]}]}
        }
    },
    "Explorer": {
        "ability_scores": {
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"const": ["navigator's tools", "explorer's pack"]}]},
            "skills": {"apply": "add", "expr": [{"const": ["survival"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"const": ["navigator's tools", "explorer's pack"]}, {"rd_choice": [{"stat": "tools"}]}]}
        }
    },
    "Entrepreneur": {
        "ability_scores": {
            "charisma": {"apply": "add", "expr": [{"const": 1}]},
            "intelligence": {"apply": "add", "expr": [{"const": 1}]}
        }
    },
    "Ship Captain/Admiral": {
        "ability_scores": {
            "wisdom": {"apply": "add", "expr": [{"const": 1}]},
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"rd_choice": martial_weapon_list}]},
            "skills": {"apply": "add", "expr": [{"const": ["perception"]}]}
        },
        "other_info": {
            "add_advantage_on": {"apply": "add", "expr": [{"const": ["perception"]}]},
            "equipment": {"apply": "add", "expr": [{"const": ["spyglass", "nautical charts"]}, {"rd_choice": [{"stat": "tools"}]}]}
        }
    },
    "Banker": {
        "ability_scores": {
            "intelligence": {"apply": "add", "expr": [{"const": 2}]}
        }
    },
    "Noble Hunter/Falconer": {
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 1}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["longbow"]}, {"rd_choice": martial_weapon_list}]},
            "skills": {"apply": "add", "expr": [{"const": ["survival"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"const": ["longbow"]}, {"rd_choice": random_weapon_list}, {"const": "hunting trap"}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.125}]}
        }
    },
    "Artist": {
        "ability_scores": {
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"rd_choice": [musical_instrument_list, random_toolkit_list]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"rd_choice": [{"stat": "tools"}]}]}
        }
    },
    "Patron of the Arts": {
        "ability_scores": {
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        }
    },
    "Specialised Doctor": {
        "ability_scores": {
            "intelligence": {"apply": "add", "expr": [{"const": 2}]}
        },
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"const": ["first aid tools"]}]},
            "skills": {"apply": "add", "expr": [{"const": ["medicine"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"const": ["first aid tools"]}, {"rd_choice": [{"stat": "tools"}]}]}
        }
    },

    "Farmer": {
        "ability_scores": {
            "constitution": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"const": ["herbalism kit", "sickle", "shovel"]}]},
            "skills": {"apply": "add", "expr": [{"rd_choice": ["animal handling", "nature"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"const": ["sickle", "shovel"]}]}
        }
    },
    "Blacksmith": {
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"const": ["smith's tools"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"const": ["smith's tools"]}, {"rd_choice": [{"stat": "tools"}]}]}
        }
    },
    "Healer": {
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"const": ["herbalism kit", "fisrt aid tools"]}]},
            "skills": {"apply": "add", "expr": [{"const": ["medicine"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"const": ["first aid tools"]}]}
        }
    },
    "Soldier": {
        "core_combat": {
            "initiative": {"apply": "add", "expr": [{"stat": "dexterity_mod"}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["shortsword", "shortbow", "javelin", "spear", "shield"]}, {"rd_choice": martial_weapon_list}]},
            "armors": {"apply": "replace", "expr": [{"max": [{"const": ArmorType.LIGHT}, {"stat": "armors"}]}]},
            "saving_throws": {"apply": "add", "expr": [{"const": ["constitution"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"rd_choice": [{"stat": "weapons"}]}, {"multiply": [6, "javelin"]}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": ["tactical training (can use the Help, or Attack action as a bonus action)"]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.75}]}
        }
    },
    "Merchant": {
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["persuasion"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"const": ["ledger", "coin pouch"]}]}
        }
    },
    "Bard": {
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"rd_choice": musical_instrument_list}]},
            "skills": {"apply": "add", "expr": [{"const": ["performance"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"rd_choice": [{"stat": "tools"}]}]}
        }
    },
    "Builder/Site Manager": {
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"rd_choice": random_toolkit_list}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"const": ["hammer", "measuring tools"]}]}
        }
    },
    "Tailor/Leatherworker": {
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"const": ["leatherworker's tools"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"const": ["leatherworker's tools", "leather/cloth scraps"]}]}
        }
    },
    "Innkeeper": {
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["perception", "insight"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"const": ["ledger", "keys"]}]}
        }
    },
    "Cook": {
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"const": ["cook's utensils"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"const": ["cook's utensils"]}]}
        }
    },
    "Brewer": {
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"const": ["brewer's supplies"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"const": ["brewer's supplies"]}]}
        }
    },
    "Apothecary": {
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"const": ["alchemist's supplies"]}]},
            "skills": {"apply": "add", "expr": [{"const": ["medicine"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"const": ["alchemist's supplies"]}]}
        }
    },
    "Priest/Monk": {
        "ability_scores": {
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["religion"]}]}
        },
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"const": MagicSource.LEARNED}]},
            "spellcasting_ability": {"apply": "replace", "expr": [{"const": "wisdom"}]},
            "known_cantrips": {"apply": "add", "expr": [{"rd_choice": cleric_cantrip_list}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"const": ["holy symbol"]}]}
        }
    },
    "Bard/Entertainer": {
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"rd_choice": [{"rd_choice": [board_games_list, musical_instrument_list]}]}]},
            "skills": {"apply": "add", "expr": [{"const": ["performance"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"rd_choice": [{"stat": "tools"}]}]}
        }
    },
    "Fisher": {
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"const": ["fishing tackle"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"const": ["fishing tackle"]}]}
        }
    },
    "Sailor": {
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["athletics"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"const": ["rope", "dagger"]}]}
        }
    },
    "Dockworker": {
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 1}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"const": ["rope", "hook"]}]}
        }
    },
    "Miner": {
        "ability_scores": {
            "constitution": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"const": ["pickaxe"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"const": ["pickaxe"]}]}
        }
    },
    "Librarian": {
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["history"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"const": ["book", "scroll"]}]}
        }
    },
    "Hunter": {
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"rd_choice": ["longbow", "light crossbow", "shortbow"]}, {"rd_choice": martial_weapon_list}]},
            "armors": {"apply": "replace", "expr": [{"max": [{"const": ArmorType.LIGHT}, {"stat": "armors"}]}]},
            "tools": {"apply": "add", "expr": [{"const": ["hunting trap"]}]},
            "skills": {"apply": "add", "expr": [{"const": ["survival"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"multiply": [4, "hunting trap"]}, {"rd_choice": [{"stat": "weapons"}]}, {"rd_choice": [{"stat": "weapons"}]}, {"multiply": [20, "arrow"]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.25}]}
        }
    },
    "Teacher/Tutor": {
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["history", "insight", "intimidation", "persuasion"]}]}
        }
    },
    "Adventurer/Mercenary": {
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"rd_choice": martial_weapon_list}, {"rd_choice": simple_weapon_list}, {"rd_choice": random_weapon_list}]},
            "armors": {"apply": "replace", "expr": [{"max": [{"const": ArmorType.LIGHT}, {"stat": "armors"}]}]},
            "skills": {"apply": "add", "expr": [{"rd_choice": random_skill_list}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"rd_choice": [{"stat": "weapons"}]}, {"rd_choice": [{"stat": "weapons"}]}, {"rd_choice": [{"stat": "weapons"}]}, {"rd_choice": [{"stat": "weapons"}]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.5}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": ["tactical training (can use the Help, or Attack action as a bonus action)"]}]}
        }
    },
    "Beggar/Vagrant": {
        "ability_scores": {
            "constitution": {"apply": "subtract", "expr": [{"const": 1}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"rd_choice": [improvised_weapon_list, {"const": ["begging bowl"]}]}]},
            "overall_cr": {
                "apply": "add",
                "expr": [{"const": -0.125}]
            }
        }
    },
    "Mage": {
        "ability_scores": {
            "intelligence": {"apply": "add", "expr": [{"const": 1}]}
        },
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"const": MagicSource.LEARNED}]},
            "spellcasting_ability": {"apply": "replace", "expr": [{"const": "intelligence"}]},
            "spell_slots": {
                "spell_slots.1": {"apply": "add", "expr": [{"rd_choice": [2, 2, 3, 4]}]},
                "spell_slots.2": {"apply": "add", "expr": [{"rd_choice": [{"max": [{"add": [{"stat": "spell_slots.1"}, -1]}, {"const": 0}]},
                                                                          {"max": [{"add": [{"stat": "spell_slots.1"}, -2]}, {"const": 0}]}]
                                                                          }]},
                "spell_slots.3": {"apply": "add", "expr": [{"rd_choice": [{"stat": "spell_slots.2"},
                                                                          {"max": [{"add": [{"stat": "spell_slots.2"}, -1]}, {"const": 0}]},
                                                                          {"divide": [{"stat": "spell_slots.2"}, 2]}]
                                                                          }]},
                "spell_slots.4": {"apply": "add", "expr": [{"rd_choice": [{"stat": "spell_slots.3"},
                                                                          {"max": [{"add": [{"stat": "spell_slots.3"}, -1]}, {"const": 0}]},
                                                                          {"divide": [{"stat": "spell_slots.3"}, 2]}]
                                                                          }]},
                "spell_slots.5": {"apply": "add", "expr": [{"rd_choice": [{"max": [{"add": [{"stat": "spell_slots.4"}, -1]}, {"const": 0}]},
                                                                          {"divide": [{"stat": "spell_slots.4"}, 2]}]
                                                                          }]},
                "spell_slots.6": {"apply": "add", "expr": [{"rd_choice": [{"max": [{"add": [{"stat": "spell_slots.5"}, -1]}, {"const": 0}]},
                                                                          {"divide": [{"stat": "spell_slots.5"}, 2]}]
                                                                          }]},
                "spell_slots.7": {"apply": "add", "expr": [{"rd_choice": [{"stat": "spell_slots.6"},
                                                                          {"max": [{"add": [{"stat": "spell_slots.6"}, -1]}, {"const": 0}]},
                                                                          {"divide": [{"stat": "spell_slots.6"}, 2]}]
                                                                          }]},
                "spell_slots.8": {"apply": "add", "expr": [{"rd_choice": [{"stat": "spell_slots.7"},
                                                                          {"divide": [{"stat": "spell_slots.7"}, 2]}]
                                                                          }]},
                "spell_slots.9": {"apply": "add", "expr": [{"rd_choice": [{"stat": "spell_slots.8"},
                                                                          {"divide": [{"stat": "spell_slots.8"}, 2]}]
                                                                          }]}
            },
            "known_spells": {"apply": "add", "expr": [{"rd_choice": [{"multiply": [wizard_spell_list, first_level_spell]}]}, {"rd_choice": [{"multiply": [wizard_spell_list, first_level_spell]}]}, {"rd_choice": [{"multiply": [wizard_spell_list, second_level_spell]}]}, {"rd_choice": wizard_spell_list}, {"rd_choice": wizard_spell_list}, {"rd_choice": wizard_spell_list}, {"rd_choice": wizard_spell_list}, {"rd_choice": wizard_spell_list}]},
            "known_cantrips": {"apply": "add", "expr": [{"rd_choice": wizard_cantrip_list}, {"rd_choice": wizard_cantrip_list}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"const": ["arcane focus"]}]},
            "overall_cr": {
                "apply": "add",
                "expr": [
                    {"const": 1.25},
                    {"multiply": [{"stat": "spell_slots.1"}, 0.03125]},
                    {"multiply": [{"stat": "spell_slots.2"}, 0.0625]},
                    {"multiply": [{"stat": "spell_slots.3"}, 0.125]},
                    {"multiply": [{"stat": "spell_slots.4"}, 0.1875]},
                    {"multiply": [{"stat": "spell_slots.5"}, 0.25]},
                    {"multiply": [{"stat": "spell_slots.6"}, 0.375]},
                    {"multiply": [{"stat": "spell_slots.7"}, 0.5]},
                    {"multiply": [{"stat": "spell_slots.8"}, 0.75]},
                    {"multiply": [{"stat": "spell_slots.9"}, 1.0]}
                ]
            }
        }
    },
    "Courier": {
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 1}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"const": ["message satchel"]}]}
        }
    },
    "Waiter": {
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"rd_choice": ["persuasion", "deception", "insight"]}]}
        }
    },
    "Doctor": {
        "ability_scores": {
            "intelligence": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"const": ["first aid tools"]}]},
            "skills": {"apply": "add", "expr": [{"const": ["medicine"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"const": ["first aid tools"]}]}
        }
    },
    "Nurse": {
        "proficiencies": {
            "toools": {"apply": "add", "expr": [{"const": ["first aid tools"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [{"const": ["first aid tool"]}]}
        }
    },

    "Farmer/Field Worker": {
        "ability_scores": {
            "constitution": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"const": ["sickle", "shovel"]}]},
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"rd_choice": [{"const": ["sickle", "pitchfork", "shovel"]}]},
                {"rd_choice": [{"const": ["rope", "bucket", "lantern"]}]}
            ]}
        }
    },
    "Shepherd": {
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["animal handling"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"const": ["wooden staff"]},
                {"rd_choice": [{"const": ["pan-flute", "horn", "whistle"]}]}
            ]}
        }
    },
    "Laborer": {
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 1}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"rd_choice": [{"const": ["hammer", "shovel", "pickaxe"]}]},
                {"rd_choice": [{"const": ["rope", "hook"]}]}
            ]}
        }
    },
    "Servant/Housemaid": {
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"rd_choice": ["insight", "perception"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"rd_choice": [{"const": ["keys", "cleaning kit"]}]},
                {"rd_choice": [{"const": ["tray", "pocket knife"]}]}
            ]}
        }
    },
    "Peddler": {
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"rd_choice": ["persuasion", "deception"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"const": ["coin pouch"]},
                {"rd_choice": [{"const": ["trinket", "small goods", "metal bauble"]}]}
            ]}
        }
    },
    "Tinker": {
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"const": ["tinker's tools"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"const": ["tinker's tools"]},
                {"rd_choice": [{"const": ["scrap parts", {"rd_choice": random_gadget}, "clockwork bits"]}]}
            ]}
        }
    },
    "Stablehand": {
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["animal handling"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"const": ["rope"]},
                {"rd_choice": [{"const": ["whip", "brush", "feed bag"]}]}
            ]}
        }
    },
    "Monk": {
        "ability_scores": {
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["religion"]}]}
        },
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"const": MagicSource.LEARNED}]},
            "spellcasting_ability": {"apply": "replace", "expr": [{"const": "wisdom"}]},
            "known_cantrips": {"apply": "add", "expr": [{"rd_choice": cleric_cantrip_list}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"const": ["staff"]},
                {"rd_choice": [{"const": ["prayer beads", "holy symbol"]}]}
            ]}
        }
    },
    "Performer": {
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"rd_choice": musical_instrument_list}]},
            "skills": {"apply": "add", "expr": [{"const": ["performance"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"rd_choice": [{"stat": "tools"}]},
                {"rd_choice": [{"const": ["costume", "mask", "props"]}]}
            ]}
        }
    },

    "Domestic Servant": {
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"rd_choice": ["insight", "perception"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"rd_choice": [{"const": ["keys", "cleaning kit"]}]},
                {"rd_choice": [{"const": ["tray", "pocket knife", "keys"]}]}
            ]}
        }
    },
    "Field Worker": {
        "ability_scores": {
            "constitution": {"apply": "add", "expr": [{"const": 1}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"rd_choice": [{"const": ["shovel", "hoe", "sickle"]}]},
                {"rd_choice": [{"const": ["rope", "bucket"]}]}
            ]}
        }
    },
    "Pleasure Performer": {
        "ability_scores": {
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"rd_choice": musical_instrument_list}, {"const": ["disguise kit"]}]},
            "skills": {"apply": "add", "expr": [{"rd_choice": ["performance", "persuasion", "deception"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"rd_choice": [{"const": ["fine clothes", "bunny costume"]}]},
                {"const": [{"const": ["perfume", "jewelry", "disguise kit",
                                      {"rd_choice": [{"const": ["poisoner's kit", "pocket knife"]}]}
                                      ]}]},
                {"rd_choice": [{"stat": "weapons"}]}
            ]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.125}]}
        }
    },

    # --- Exotic occupations ---
    "Monster Hunter": {
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [
                {"rd_choice": ["longbow", "shortbow"]},
                {"rd_choice": ["longbow", "heavy crossbow", "shortsword"]},
                {"rd_choice": martial_weapon_list}
            ]},
            "tools": {"apply": "add", "expr": [{"const": ["hunting trap"]}]},
            "skills": {"apply": "add", "expr": [{"const": ["survival"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"rd_choice": [{"stat": "weapons"}]},
                {"multiply": [4, "hunting trap"]},
                {"multiply": [20, "arrow"]},
                {"rd_choice": [{"stat": "weapons"}]}
            ]},
            "overall_cr": {"appkly": "add", "expr": [{"const": 0.75}]}
        }
    },
    "Witch/Warlock": {
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"const": MagicSource.LEARNED}]},
            "spellcasting_ability": {"apply": "replace", "expr": [{"rd_choice": ["wisdom", "charisma"]}]},
            "spell_slots": {
                "spell_slots.1": {"apply": "add", "expr": [{"rd_choice": [2, 2, 3, 4]}]},
                "spell_slots.2": {"apply": "add", "expr": [{"rd_choice": [{"max": [{"add": [{"stat": "spell_slots.1"}, -1]}, {"const": 0}]},
                                                                          {"max": [{"add": [{"stat": "spell_slots.1"}, -2]}, {"const": 0}]}]
                                                                          }]},
                "spell_slots.3": {"apply": "add", "expr": [{"rd_choice": [{"stat": "spell_slots.2"},
                                                                          {"max": [{"add": [{"stat": "spell_slots.2"}, -1]}, {"const": 0}]},
                                                                          {"divide": [{"stat": "spell_slots.2"}, 2]}]
                                                                          }]},
                "spell_slots.4": {"apply": "add", "expr": [{"rd_choice": [{"stat": "spell_slots.3"},
                                                                          {"max": [{"add": [{"stat": "spell_slots.3"}, -1]}, {"const": 0}]},
                                                                          {"divide": [{"stat": "spell_slots.3"}, 2]}]
                                                                          }]},
                "spell_slots.5": {"apply": "add", "expr": [{"rd_choice": [{"max": [{"add": [{"stat": "spell_slots.4"}, -1]}, {"const": 0}]},
                                                                          {"divide": [{"stat": "spell_slots.4"}, 2]}]
                                                                          }]},
                "spell_slots.6": {"apply": "add", "expr": [{"rd_choice": [{"max": [{"add": [{"stat": "spell_slots.5"}, -1]}, {"const": 0}]},
                                                                          {"divide": [{"stat": "spell_slots.5"}, 2]}]
                                                                          }]},
                "spell_slots.7": {"apply": "add", "expr": [{"rd_choice": [{"stat": "spell_slots.6"},
                                                                          {"max": [{"add": [{"stat": "spell_slots.6"}, -1]}, {"const": 0}]},
                                                                          {"divide": [{"stat": "spell_slots.6"}, 2]}]
                                                                          }]},
                "spell_slots.8": {"apply": "add", "expr": [{"rd_choice": [{"stat": "spell_slots.7"},
                                                                          {"divide": [{"stat": "spell_slots.7"}, 2]}]
                                                                          }]},
                "spell_slots.9": {"apply": "add", "expr": [{"rd_choice": [{"stat": "spell_slots.8"},
                                                                          {"divide": [{"stat": "spell_slots.8"}, 2]}]
                                                                          }]}
            },
            "known_spells": {"apply": "add", "expr": [
                {"rd_choice": [{"multiply": [warlock_spell_list, first_level_spell]}]},
                {"rd_choice": [{"multiply": [wizard_spell_list, first_level_spell]}]}, #it's not typo: i want diversity
                {"rd_choice": warlock_spell_list},
                {"rd_choice": wizard_spell_list},
                {"rd_choice": warlock_spell_list},
                {"rd_choice": wizard_spell_list},
                {"rd_choice": warlock_spell_list},
                {"rd_choice": wizard_spell_list},
                {"rd_choice": warlock_spell_list},
                {"rd_choice": wizard_spell_list}
            ]},
            "known_cantrips": {"apply": "add", "expr": [{"rd_choice": warlock_cantrip_list},
                                                        {"rd_choice": wizard_cantrip_list}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"const": ["arcane focus"]},
                {"rd_choice": ["large pointy hat", "herbalist's kit", "bone charms"]},
                {"rd_choice": [{"stat": "weapons"}]}
            ]},
            "overall_cr": {
                "apply": "add",
                "expr": [
                    {"const": 1.0},
                    {"multiply": [{"stat": "spell_slots.1"}, 0.03125]},
                    {"multiply": [{"stat": "spell_slots.2"}, 0.0625]},
                    {"multiply": [{"stat": "spell_slots.3"}, 0.125]},
                    {"multiply": [{"stat": "spell_slots.4"}, 0.1875]},
                    {"multiply": [{"stat": "spell_slots.5"}, 0.25]},
                    {"multiply": [{"stat": "spell_slots.6"}, 0.375]},
                    {"multiply": [{"stat": "spell_slots.7"}, 0.5]},
                    {"multiply": [{"stat": "spell_slots.8"}, 0.75]},
                    {"multiply": [{"stat": "spell_slots.9"}, 1.0]}
                ]
            }
        }
    },
    "Necromancer": {
        "ability_scores": {
            "intelligence": {"apply": "add", "expr": [{"const": 1}]}
        },
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"const": MagicSource.LEARNED}]},
            "spellcasting_ability": {"apply": "replace", "expr": [{"const": "intelligence"}]},
            "spell_slots": {
                "spell_slots.1": {"apply": "add", "expr": [{"rd_choice": [2, 2, 3, 4, 5]}]},
                "spell_slots.2": {"apply": "add", "expr": [{"rd_choice": [{"max": [{"add": [{"stat": "spell_slots.1"}, -1]}, {"const": 0}]},
                                                                          {"max": [{"add": [{"stat": "spell_slots.1"}, -2]}, {"const": 0}]}]
                                                                          }]},
                "spell_slots.3": {"apply": "add", "expr": [{"rd_choice": [{"stat": "spell_slots.2"},
                                                                          {"max": [{"add": [{"stat": "spell_slots.2"}, -1]}, {"const": 0}]},
                                                                          {"divide": [{"stat": "spell_slots.2"}, 2]}]
                                                                          }]},
                "spell_slots.4": {"apply": "add", "expr": [{"rd_choice": [{"stat": "spell_slots.3"},
                                                                          {"max": [{"add": [{"stat": "spell_slots.3"}, -1]}, {"const": 0}]},
                                                                          {"divide": [{"stat": "spell_slots.3"}, 2]}]
                                                                          }]},
                "spell_slots.5": {"apply": "add", "expr": [{"rd_choice": [{"max": [{"add": [{"stat": "spell_slots.4"}, -1]}, {"const": 0}]},
                                                                          {"divide": [{"stat": "spell_slots.4"}, 2]}]
                                                                          }]},
                "spell_slots.6": {"apply": "add", "expr": [{"rd_choice": [{"max": [{"add": [{"stat": "spell_slots.5"}, -1]}, {"const": 0}]},
                                                                          {"divide": [{"stat": "spell_slots.5"}, 2]}]
                                                                          }]},
                "spell_slots.7": {"apply": "add", "expr": [{"rd_choice": [{"stat": "spell_slots.6"},
                                                                          {"max": [{"add": [{"stat": "spell_slots.6"}, -1]}, {"const": 0}]},
                                                                          {"divide": [{"stat": "spell_slots.6"}, 2]}]
                                                                          }]},
                "spell_slots.8": {"apply": "add", "expr": [{"rd_choice": [{"stat": "spell_slots.7"},
                                                                          {"divide": [{"stat": "spell_slots.7"}, 2]}]
                                                                          }]},
                "spell_slots.9": {"apply": "add", "expr": [{"rd_choice": [{"stat": "spell_slots.8"},
                                                                          {"divide": [{"stat": "spell_slots.8"}, 2]}]
                                                                          }]}
            }, # Spellcasting slot levels vs count example
            "known_spells": {"apply": "add", "expr": [
                {"rd_choice": ["false life", "ray of sickness", "inflict wounds", "wrathful smite"]},
                {"rd_choice": ["death armor", "gentle repose", "ray of enfeeblement", "false life", "inflict wounds"]},
                {"rd_choice": ["animate dead", "vampiric touch", "feign death", "speak with dead", "bestow curse"]},
                {"rd_choice": ["blight", "contagion", "raise dead", "reincarnate"]},
                {"const": ["finger of death", "summon undead"]}
            ]},
            "known_cantrips": {"apply": "add", "expr": [{"rd_choice": ["chill touch", "spare the dying", "toll the dead"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"const": ["arcane focus"]},
                {"rd_choice": ["bone cage", "animal's skull", "grave dust pouch"]}
                ]},
                "overall_cr": {"apply": "add", "expr": [{"const": 1.00},
                                        {"multiply": [{"stat": "spell_slots.1"}, 0.03125]},
                                        {"multiply": [{"stat": "spell_slots.2"}, 0.0625]},
                                        {"multiply": [{"stat": "spell_slots.3"}, 0.5]},
                                        {"multiply": [{"stat": "spell_slots.4"}, 0.125]},
                                        {"multiply": [{"stat": "spell_slots.5"}, 0.25]},
                                        {"multiply": [{"stat": "spell_slots.6"}, 0.375]},
                                        {"multiply": [{"stat": "spell_slots.7"}, 0.5]},
                                        {"multiply": [{"stat": "spell_slots.8"}, 0.75]},
                                        {"multiply": [{"stat": "spell_slots.9"}, 1]}
            ]}
        }
    },
    "Oracle/Dream Interpreter": {
        "ability_scores": {
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"const": MagicSource.LEARNED}]},
            "spellcasting_ability": {"apply": "replace", "expr": [{"const": "wisdom"}]},
            "known_cantrips": {"apply": "add", "expr": [{"rd_choice": cleric_cantrip_list}]}
        },
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["insight"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"rd_choice": ["tarot cards", "crystal ball", "unholy symbol"]}
                ]},
                "overall_cr": {"apply": "add", "expr": [{"const": 0.0325}]}
        }
    },
    "Beast Tamer": {
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": ["whip"]}]},
            "skills": {"apply": "add", "expr": [{"const": ["animal handling"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"const": ["whip", "hunting trap"]},
                {"rd_choice": ["feed bag", "fur cloak", "beast whistle"]},
                {"rd_choice": [{"stat": "weapons"}]}
            ]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.125}]}
        }
    },
    "Familiar Keeper": {
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"const": MagicSource.LEARNED}]},
            "spellcasting_ability": {"apply": "replace", "expr": [{"rd_choice": ["intelligence", "wisdom"]}]},
            "known_spells": {"apply": "add", "expr": [{"rd_choice": ["find familiar (free at will)"]}]},
            "known_cantrips": {"apply": "add", "expr": [{"rd_choice": ["mage hand", "minor illusion", "prestidigitation"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"const": ["arcane focus"]},
                {"rd_choice": ["small cage", "hunting trap", "beast whistle"]},
                {"rd_choice": [{"stat": "weapons"}]}
            ]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.25}]}
        }
    },
    "Artifact Collector": {
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"rd_choice": ["history", "arcana"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"rd_choice": ["ancient relic", "mysterious artifact"]},
                {"rd_choice": ["map fragments", "notes"]},
                {"rd_choice": [{"stat": "weapons"}]}
            ]}
        }
    },
    "Inventor": {
        "ability_scores": {
            "intelligence": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"const": ["tinker's tools"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"const": ["tinker's tools"]},
                {"rd_choice": [{"rd_choice": random_gadget}, "mechanical parts"]},
                {"rd_choice": [{"rd_choice": random_gadget}, "mechanical parts"]},
                {"rd_choice": [{"stat": "weapons"}]}
            ]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.0325}]}
        }
    },
    "Pirate": {
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [
                {"const": ["scimitar", "dagger", "flintlock pistol"]},
                {"rd_choice": random_weapon_list}
            ]},
            "skills": {"apply": "add", "expr": [{"const": ["athletics"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"rd_choice": [{"stat": "weapons"}]},
                {"const": ["rope", "dagger"]},
                {"rd_choice": ["rum bottle", "coin pouch"]},
                {"rd_choice": [{"stat": "weapons"}]},
                {"rd_choice": [{"stat": "weapons"}]},
                {"rd_choice": [{"stat": "weapons"}]}
            ]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.35}]}
        }
    },
    "Gravekeeper": {
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"const": ["shovel"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"const": ["shovel"]},
                {"rd_choice": [{"const": ["lantern", "bells"]}]}
            ]}
        }
    },
    "Assassin/Spy": {
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [
                {"const": ["dagger"]},
                {"rd_choice": martial_weapon_list}
            ]},
            "armors": {"apply": "replace", "expr": [{"max": [{"const": ArmorType.LIGHT}, {"stat": "armors"}]}]},
            "tools": {"apply": "add", "expr": [{"const": ["disguise kit", "thieves' tools", "poisoner's kit"]}]},
            "skills": {"apply": "add", "expr": [{"const": ["stealth", "deception"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"multiply": [2, "dagger"]},
                {"rd_choice": [{"stat": "weapons"}]},
                {"stat": "tools"}
            ]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.50}]}
        }
    },
    "Magical Item Broker": {
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["persuasion"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"rd_choice": [{"rd_choice": sentient_item_list}, {"rd_choice": enchanted_weapon_list}]},
                {"rd_choice": [{"rd_choice": sentient_item_list}, {"rd_choice": enchanted_weapon_list}]},
                {"const": ["coin pouch", {"rd_choice": random_magical_charms}]}
            ]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.75}]}
        }
    },
    "Rune Engraver/Enchanter": {
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"const": ["tinker's tools", "smith's tools"]}]}
        },
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"const": MagicSource.LEARNED}]},
            "known_cantrips": {"apply": "add", "expr": [{"rd_choice": ["true strike", "mending"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"const": ["tinker's tools","smith's tools"]},
                {"rd_choice": [{"stat": "weapons"}]},
                {"rd_choice": [enchanted_weapon_list]}
            ]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.5}]}
        }
    },
    "Wyvern Keeper": {
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["animal handling"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"const": ["whip", "hunting trap", "rope", "wyvern shield (fire immunity)"]},
                {"rd_choice": ["heavy chains", "feed bag", "beast whistle"]},
                {"rd_choice": [{"stat": "weapons"}]}
            ]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.50}]}
        }
    },
    "Demonologist": {
        "ability_scores": {
            "intelligence": {"apply": "add", "expr": [{"const": 1}]}
        },
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"const": MagicSource.LEARNED}]},
            "spellcasting_ability": {"apply": "replace", "expr": [{"rd_choice": ["intelligence", "charisma"]}]},
            "spell_slots": {
                "spell_slots.1": {"apply": "add", "expr": [{"const": 2}]},
                "spell_slots.2": {"apply": "add", "expr": [{"const": 2}]},
                "spell_slots.3": {"apply": "add", "expr": [{"const": 1}]},
                "spell_slots.4": {"apply": "add", "expr": [{"rd_choice": [1, 0]}]},
                "spell_slots.5": {"apply": "add", "expr": [{"rd_choice": [1, 0]}]},
                "spell_slots.6": {"apply": "add", "expr": [{"rd_choice": [1, 0, 0]}]},
            },
            "known_spells": {"apply": "add", "expr": [
                {"rd_choice": ["hellish rebuke (free 3/day)", "command(free 1/day)"]},
                {"rd_choice": ["summon fiend", "counterspell", "dispel magic"]}
            ]},
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"const": ["arcane focus"]},
                {"rd_choice": ["unholy symbol", {"rd_choice": sentient_item_list}]},
                {"rd_choice": [{"stat": "weapons"}]}
            ]},
            "overall_cr": {
                "apply": "add",
                "expr": [
                    {"const": 0.75},
                    {"multiply": [{"stat": "spell_slots.1"}, 0.03125]},
                    {"multiply": [{"stat": "spell_slots.2"}, 0.0625]},
                    {"multiply": [{"stat": "spell_slots.3"}, 0.125]},
                    {"multiply": [{"stat": "spell_slots.4"}, 0.1875]},
                    {"multiply": [{"stat": "spell_slots.5"}, 0.25]},
                    {"multiply": [{"stat": "spell_slots.6"}, 0.375]}
                ]
            }
        }
    },
    "Traveler": {
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"const": ["map", "bedroll"]},
                {"rd_choice": ["walking stick", "pocket knife", "compass"]},
                {"rd_choice": [{"stat": "weapons"}]},
                {"rd_choice": [{"stat": "weapons"}]}
            ]}
        }
    },
    "Elemental Binder": {
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"const": MagicSource.LEARNED}]},
            "spellcasting_ability": {"apply": "replace", "expr": [{"const": "intelligence"}]},
            "spell_slots": {
                "spell_slots.1": {"apply": "add", "expr": [{"const": 3}]},
                "spell_slots.2": {"apply": "add", "expr": [{"const": 2}]},
                "spell_slots.3": {"apply": "add", "expr": [{"rd_choice": [1, 2]}]},
                "spell_slots.4": {"apply": "add", "expr": [{"rd_choice": [1, 0]}]},
                "spell_slots.5": {"apply": "add", "expr": [{"rd_choice": [1, 0]}]}
            },
            "known_spells": {"apply": "add", "expr": [
                {"rd_choice": ["burning hands", "fog cloud", "dragon's breath", "elemental weapon"]},
                {"rd_choice": ["fireball", "call lightning", "wall of stone", "wind wall"]}
            ]},
            "known_cantrips": {"apply": "add", "expr": [{"rd_choice": ["fire bolt", "ray of frost", "light", "acid splash"]}, {"const": "elementalism"}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"const": ["arcane focus"]},
                {"rd_choice": random_magical_charms},
                {"rd_choice": [{"stat": "weapons"}]}
            ]},
            "overall_cr": {
                "apply": "add",
                "expr": [
                    {"const": 0.75},
                    {"multiply": [{"stat": "spell_slots.1"}, 0.03125]},
                    {"multiply": [{"stat": "spell_slots.2"}, 0.0625]},
                    {"multiply": [{"stat": "spell_slots.3"}, 0.125]},
                    {"multiply": [{"stat": "spell_slots.4"}, 0.1875]},
                    {"multiply": [{"stat": "spell_slots.5"}, 0.25]}
                ]
            }
        }
    },
    "Chronomancer": {
        "ability_scores": {
            "intelligence": {"apply": "add", "expr": [{"const": 1}]}
        },
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"const": MagicSource.LEARNED}]},
            "spellcasting_ability": {"apply": "replace", "expr": [{"const": "intelligence"}]},
            "spell_slots": {
                "spell_slots.1": {"apply": "add", "expr": [{"rd_choice": [2, 2, 3, 4]}]},
                "spell_slots.2": {"apply": "add", "expr": [{"rd_choice": [{"max": [{"add": [{"stat": "spell_slots.1"}, -1]}, {"const": 0}]},
                                                                          {"max": [{"add": [{"stat": "spell_slots.1"}, -2]}, {"const": 0}]}]
                                                                          }]},
                "spell_slots.3": {"apply": "add", "expr": [{"rd_choice": [{"stat": "spell_slots.2"},
                                                                          {"max": [{"add": [{"stat": "spell_slots.2"}, -1]}, {"const": 0}]},
                                                                          {"divide": [{"stat": "spell_slots.2"}, 2]}]
                                                                          }]},
                "spell_slots.4": {"apply": "add", "expr": [{"rd_choice": [{"stat": "spell_slots.3"},
                                                                          {"max": [{"add": [{"stat": "spell_slots.3"}, -1]}, {"const": 0}]},
                                                                          {"divide": [{"stat": "spell_slots.3"}, 2]}]
                                                                          }]},
                "spell_slots.5": {"apply": "add", "expr": [{"rd_choice": [{"max": [{"add": [{"stat": "spell_slots.4"}, -1]}, {"const": 0}]},
                                                                          {"divide": [{"stat": "spell_slots.4"}, 2]}]
                                                                          }]},
                "spell_slots.6": {"apply": "add", "expr": [{"rd_choice": [{"max": [{"add": [{"stat": "spell_slots.5"}, -1]}, {"const": 0}]},
                                                                          {"divide": [{"stat": "spell_slots.5"}, 2]}]
                                                                          }]},
                "spell_slots.7": {"apply": "add", "expr": [{"rd_choice": [{"stat": "spell_slots.6"},
                                                                          {"max": [{"add": [{"stat": "spell_slots.6"}, -1]}, {"const": 0}]},
                                                                          {"divide": [{"stat": "spell_slots.6"}, 2]}]
                                                                          }]},
                "spell_slots.8": {"apply": "add", "expr": [{"rd_choice": [{"stat": "spell_slots.7"},
                                                                          {"divide": [{"stat": "spell_slots.7"}, 2]}]
                                                                          }]},
                "spell_slots.9": {"apply": "add", "expr": [{"rd_choice": [{"stat": "spell_slots.8"},
                                                                          {"divide": [{"stat": "spell_slots.8"}, 2]}]
                                                                          }]}
            },
            "known_spells": {"apply": "add", "expr": [
                {"rd_choice": ["slow", "hold person", "silvery barbs"]},
                {"rd_choice": ["haste", "misty step", "blink (free 1/day)"]},
                {"const": "time stop (free 1/day)"}
            ]},
            "known_cantrips": {"apply": "add", "expr": [{"rd_choice": ["mage hand", "minor illusion", "prestidigitation"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"const": ["arcane focus"]},
                {"rd_choice": ["cursed timeline map", "pocket watch", "hourglass"]},
                {"rd_choice": [{"stat": "weapons"}]}
            ]},
            "overall_cr": {
                "apply": "add",
                "expr": [
                    {"const": 1.25},
                    {"multiply": [{"stat": "spell_slots.1"}, 0.03125]},
                    {"multiply": [{"stat": "spell_slots.2"}, 0.0625]},
                    {"multiply": [{"stat": "spell_slots.3"}, 0.125]},
                    {"multiply": [{"stat": "spell_slots.4"}, 0.1875]},
                    {"multiply": [{"stat": "spell_slots.5"}, 0.25]},
                    {"multiply": [{"stat": "spell_slots.6"}, 0.375]},
                    {"multiply": [{"stat": "spell_slots.7"}, 0.5]},
                    {"multiply": [{"stat": "spell_slots.8"}, 0.75]},
                    {"multiply": [{"stat": "spell_slots.9"}, 1.0]}
                ]
            }
        }
    },
    "Portal Keeper": {
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"rd_choice": ["portal key", "sigil stone"]},
                {"rd_choice": [{"stat": "weapons"}]},
                {"rd_choice": [{"stat": "weapons"}]}
            ]}
        }
    },
    "Astrologer": {
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["arcana", "history"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"const": ["star charts"]},
                {"rd_choice": ["telescope", "astrolabe"]},
                {"rd_choice": [{"stat": "weapons"}]}
            ]}
        }
    },
    "Vet/Beasts' Doctor": {
        "proficiencies": {
            "tools": {"apply": "add", "expr": [{"const": ["first aid tools"]}]},
            "skills": {"apply": "add", "expr": [{"const": ["medicine", "animal handling"]}]}
        },
        "magic": {
            "magic_source": {"apply": "replace", "expr": [{"const": MagicSource.LEARNED}]},
            "spellcasting_ability": {"apply": "replace", "expr": [{"const": "wisdom"}]},
            "known_spells": {"apply": "add", "expr": [{"rd_choice": ["cure wounds (free 3/day)", "calm emotions (free at will)", "speak with animals (free at will)"]},
                                                      {"const": "animal friendship (free at will)"}]},
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"const": ["first aid tools", "feed bag"]}
            ]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.50}]}
        }
    },
    "Arms Dealer/Drug Dealer": {
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"rd_choice": random_weapon_list}]},
            "tools": {"apply": "add", "expr": [{"rd_choice": ["poisoner's kit", "alchemist's supplies", "disguise kit", "thieves' tools", "smith's tools"]}]},
            "skills": {"apply": "add", "expr": [{"const": ["deception"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"rd_choice": [{"add":
                    [{"rd_choice": random_weapon_list},
                    {"rd_choice": exotic_weapon_list},
                    {"rd_choice": exotic_weapon_list}]
                }, {"add": [
                    {"rd_choice": random_drug_list},
                    {"rd_choice": random_drug_list},
                    {"rd_choice": random_drug_list}
                ]}]},
                {"rd_choice": [{"stat": "weapons"}]}
            ]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.25}]}
        }
    },
    "Slave Trader": {
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["intimidation"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"const": ["chains"]},
                {"rd_choice": ["whip", "ledger", "arcane sigil"]},
                {"rd_choice": [{"stat": "weapons"}]}
            ]}
        }
    },
    "Mafia Boss": {
        "ability_scores": {
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"rd_choice": random_weapon_list}]},
            "skills": {"apply": "add", "expr": [{"const": ["intimidation", "persuasion"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"rd_choice": [{"stat": "weapons"}]},
                {"rd_choice": ["coin pouch", "jewelry", "cigar", "goblet of wine"]},
                {"const": ["fine clothes"]},
                {"rd_choice": [{"stat": "weapons"}]}
            ]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.125}]}
        }
    },
    "Gangster": {
        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"rd_choice": random_weapon_list}]},
            "skills": {"apply": "add", "expr": [{"const": ["intimidation"]}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"rd_choice": [{"stat": "weapons"}]},
                {"rd_choice": ["coin pouch", "cloak", "hood", "cigarette"]},
                {"rd_choice": [{"stat": "weapons"}]}
            ]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.125}]}
        }
    },
    "Other": {
        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"rd_choice": random_skill_list}]}
        },
        "other_info": {
            "equipment": {"apply": "add", "expr": [
                {"rd_choice": [{"stat": "weapons"}, {"rd_choice": random_toolkit_list}]}
            ]}
        }
    }
}

employment_stages = {
    "Unemployed": {
        "other_info": {
            "coins": {
                "apply": "multiply",
                "expr": [{"const": 0.50}]
            }
        }
    },

    "Apprentice/Student": {
        "other_info": {
            "coins": {
                "apply": "multiply",
                "expr": [{"const": 0.70}]
            },
            "equipment": {
                "apply": "add",
                "expr": [{"rd_choice": apprentice_equipment_list},
                         {"rd_choice": [[], {"rd_choice": employment_document_list}]}]
            }
        }
    },

    "Minor Worker": {
        "other_info": {
            "coins": {
                "apply": "multiply",
                "expr": [{"const": 0.85}]
            },
            "equipment": {
                "apply": "add",
                "expr": [{"rd_choice": worker_employment_equipment_list},
                         {"rd_choice": [[], {"rd_choice": employment_document_list}]}]
            }
        }
    },

    "Full-time Occupation": {
        "other_info": {
            "coins": {
                "apply": "multiply",
                "expr": [{"const": 1.00}]
            },
            "equipment": {
                "apply": "add",
                "expr": [{"rd_choice": worker_employment_equipment_list},
                         {"rd_choice": employment_document_list}]
            }
        }
    },

    "Retired": {
        "other_info": {
            "coins": {
                "apply": "multiply",
                "expr": [{"const": 0.80}]
            },
            "equipment": {
                "apply": "add",
                "expr": [{"rd_choice": retired_employment_equipment_list}]
            }
        }
    },

    "Advisor": {
        "other_info": {
            "coins": {
                "apply": "multiply",
                "expr": [{"const": 1.25}]
            },
            "equipment": {
                "apply": "add",
                "expr": [{"rd_choice": advisor_equipment_list},
                         {"rd_choice": employment_document_list}]
            }
        }
    },

    "Minor Duties": {
        "other_info": {
            "coins": {
                "apply": "multiply",
                "expr": [{"const": 1.10}]
            },
            "equipment": {
                "apply": "add",
                "expr": [{"rd_choice": employment_document_list},
                         {"rd_choice": [[], [], [], {"rd_choice": worker_employment_equipment_list}]}]
            }
        }
    }
}

backstory_seed = {
    "Lost heir": {
        "core_combat": {
            "hp": {"apply": "add", "expr": [{"const": 0}]},
            "hp_dice": {"apply": "add", "expr": [{"const": 0}]},
            "ac": {"apply": "add", "expr": [{"const": 0}]},
            "initiative": {"apply": "add", "expr": [{"const": 0}]},
            "speed_bonus": {"apply": "add", "expr": [{"const": 0}]}
        },

        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 0}]},
            "dexterity": {"apply": "add", "expr": [{"const": 0}]},
            "constitution": {"apply": "add", "expr": [{"const": 0}]},
            "intelligence": {"apply": "add", "expr": [{"const": 1}]},
            "wisdom": {"apply": "add", "expr": [{"const": 0}]},
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },

        "proficiencies": {
            "weapons": {"apply": "add", "expr": [{"const": []}]},
            "armors": {"apply": "add", "expr": [{"const": 0}]},
            "tools": {"apply": "add", "expr": [{"const": []}]},
            "skills": {"apply": "add", "expr": [{"const": ["history", "persuasion"]}]},
            "saving_throws": {"apply": "add", "expr": [{"const": []}]}
        },

        "magic": {
            "magic_source": {"apply": "add", "expr": [{"const": 0}]},
            "spellcasting_ability": {"apply": "add", "expr": [{"const": 0}]},
            "spell_slots": {"apply": "add", "expr": [{"const": 0}]},
            "known_spells": {"apply": "add", "expr": [{"const": 0}]},
            "known_cantrips": {"apply": "add", "expr": [{"const": 0}]}
        },

        "other_info": {
            "coins": {"apply": "add", "expr": [{"multiply": [
                                                            {"rd_choice": [1.00, 2.00, 3.00]},
                                                            {"rd_choice": [1.00, 2.00, 3.00]},
                                                            {"rd_choice": [1.00, 2.00, 3.00]}
                                                            ]}]},
            "equipment": {"apply": "add", "expr": [{"rd_choice": [
                                                        "family signet",
                                                        "heirloom jewelry",
                                                        "old family document",
                                                        "noble insignia"
                                                    ]}]},
            "resistances": {"apply": "add", "expr": [{"const": []}]},
            "immunities": {"apply": "add", "expr": [{"const": []}]},
            "vulnerabilities": {"apply": "add", "expr": [{"const": []}]},
            "add_advantage_on": {"apply": "add", "expr": [{"const":  "checks related to formal etiquette"}]},
            "add_disadvantage_on": {"apply": "add", "expr": [{"const": []}]},
            "other_physical_features": {"apply": "add", "expr": [{"const": []}]}
        }
    },
    "Exiled noble": {
        "ability_scores": {
            "wisdom": {"apply": "add", "expr": [{"const": 1}]},
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },

        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["insight", "persuasion"]}]}
        },

        "other_info": {
            "equipment": {"apply": "add", "expr": [{"rd_choice": [
                                                        "family signet",
                                                        "noble insignia",
                                                        "sealed letter of lineage",
                                                        "old ceremonial garment"
                                                    ]}]},
            "add_advantage_on": {"apply": "add", "expr": [{"const": [{"const": "recognizing noble customs"}]}]},
            "add_disadvantage_on": {"apply": "add", "expr": [{"const": ["social interactions with nobles"]}]}
        }
    },
    "Former soldier": {
        "core_combat": {
            "initiative": {"apply": "add", "expr": [{"stat": "proficiency_bonus"}]}
        },

        "ability_scores": {
            "constitution": {"apply": "add", "expr": [{"const": 1}]}
        },

        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["intimidation", "survival", "athletics"]}]},
            "weapons": {"apply": "add", "expr": [{"rd_choice": martial_weapon_list}]}
        },

        "other_info": {
            "equipment": {"apply": "add", "expr": [{"rd_choice": [
                                                        "old military insignia",
                                                        "campaign medal",
                                                        "old military ID",
                                                        "old uniform piece"
                                                    ]}]},
            "add_advantage_on": {"apply": "add", "expr": [{"const": [{"const": "social interaction with army members"}]}]}
        }
    },
    "Wandering scholar": {
        "ability_scores": {
            "intelligence": {"apply": "add", "expr": [{"const": 2}]}
        },

        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["history", "investigation"]}]},
            "tools": {"apply": "add", "expr": [{"rd_choice": ["calligrapher's supplies", "cartographer's tools"]}]}
        },

        "other_info": {
            "equipment": {"apply": "add", "expr": [{"rd_choice": [
                                                            "research journal",
                                                            "collection of annotated maps",
                                                            "scholarly reference book",
                                                            "bundle of research notes"
                                                        ]}]},
            "add_advantage_on": {"apply": "add", "expr": [{"const": "recalling historical information"}]}
        }
    },
    "Cursed individual": {
        "ability_scores": {
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },

        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["arcana", "survival"]}]}
        },

        "other_info": {
            "resistances": {
                "apply": "add",
                "expr": [{"rd_choice": ["necrotic", "psychic", "poison"]}]
            },
            "add_advantage_on": {
                "apply": "add",
                "expr": [{"const": "identifying supernatural curses"}]
            },
            "add_disadvantage_on": {
                "apply": "add",
                "expr": [{"const": "interactions related to the curse"}]
            },
            "other_physical_features": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "cursed mark: visible mark associated with the curse",
                    "unnatural eyes: eyes visibly altered by the curse",
                    "shadow distortion: shadow behaves unnaturally"
                ]}]
            },
            "overall_cr": {"apply": "add", "expr": [{"const": 0.125}]}
        }
    },
    "Plague survivor": {
        "ability_scores": {
            "constitution": {"apply": "add", "expr": [{"const": 1}]}
        },

        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["medicine", "survival"]}]}
        },

        "other_info": {
            "resistances": {
                "apply": "add",
                "expr": [{"const": ["poison"]}]
            },
            "add_advantage_on": {
                "apply": "add",
                "expr": [{"const": "resisting diseses"}]
            }
        }
    },
    "Refugee from the North/South/East/West": {
        "ability_scores": {
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },

        "proficiencies": {
            "skills": {
                "apply": "add",
                "expr": [{"const": ["survival", "perception"]}]
            }
        },

        "other_info": {
            "add_advantage_on": {
                "apply": "add",
                "expr": [{"const": "finding shelter and food in survival checks"}]
            },
            "equipment": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "old regional keepsake",
                    "worn travel map",
                    "family photograph or portrait",
                    "small bundle of belongings"
                ]}]
            }
        }
    },
    "Escaped experiment": {
        "ability_scores": {
            "constitution": {"apply": "add", "expr": [{"const": 1}]}
        },

        "proficiencies": {
            "skills": {
                "apply": "add",
                "expr": [{"const": ["arcana", "survival"]}]
            }
        },

        "other_info": {
            "resistances": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "fire",
                    "cold",
                    "lightning",
                    "acid",
                    "poison",
                    "psychic"
                ]}]
            },
            "other_physical_features": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "unnatural scarification: strange scars left by experimentation",
                    "arcane implant: a foreign mechanism or magical object embedded in the body",
                    "altered eyes: eyes visibly altered by experiments",
                    "unnatural markings: patterns appeared on the body after the experiments"
                ]}]
            }
        }
    },
    "Disgraced knight": {
        "core_combat": {
            "ac": {"apply": "add", "expr": [{"const": 1}]}
        },

        "ability_scores": {
            "strenght": {"apply": "add", "expr": [{"const": 1}]}
        },

        "proficiencies": {
            "weapons": {
                "apply": "add",
                "expr": [{"const": ["longsword", "lance", "shield"]}]
            },
            "armors": {
                "apply": "replace",
                "expr": [{"max": [
                    {"const": ArmorType.MEDIUM},
                    {"stat": "armors"}
                ]}]
            },
            "skills": {
                "apply": "add",
                "expr": [{"const": ["athletics", "persuasion"]}]
            }
        },

        "other_info": {
            "equipment": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "damaged heraldic shield",
                    "old knightly insignia",
                    "worn ceremonial cloak",
                    "broken family crest"
                ]}]
            },
            "add_advantage_on": {
                "apply": "add",
                "expr": [{"const": "recognizing military and noble etiquette"}]
            },
            "add_disadvantage_on": {
                "apply": "add",
                "expr": [{"const": "interactions with people"}]
            },
            "other_physical_features": {
                "apply": "add",
                "expr": ["action surge (can make a second attack as part of his attack action, 1/day)"]
            },
            "overall_cr": {"apply": "add", "expr": [{"const": 0.125}]}
        }
    },
    "Amnesiac drifter": {
        "ability_scores": {
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },

        "proficiencies": {
            "skills": {
                "apply": "add",
                "expr": [{"const": ["perception", "insight"]}]
            }
        },

        "other_info": {
            "add_advantage_on": {
                "apply": "add",
                "expr": [{"const": "dream interpretation"}]
            },
            "other_physical_features": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "mysterious scar: a prominent scar with an unknown origin",
                    "unknown tattoo: a symbol whose meaning the character does not remember",
                    "familiar accent: speech patterns suggesting an unknown place of origin"
                ]}]
            }
        }
    },
    "Former slave": {
        "ability_scores": {
            "constitution": {"apply": "add", "expr": [{"const": 1}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },

        "proficiencies": {
            "skills": {
                "apply": "add",
                "expr": [{"const": ["survival", "insight"]}]
            }
        },

        "other_info": {
            "add_advantage_on": {
                "apply": "add",
                "expr": [{"const": ["constitution checks against exhaustion"]}]
            },
            "equipment": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "old identification tag",
                    "keepsake from their former life as a slave",
                    "small personal memento",
                    "worn piece of clothing from their former owner"
                ]}]
            }
        }
    },
    "Treasure hunter": {
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 1}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },

        "proficiencies": {
            "skills": {
                "apply": "add",
                "expr": [{"const": ["perception", "investigation", "survival"]}]
            },
            "tools": {
                "apply": "add",
                "expr": [{"const": ["thieves' tools"]}]
            }
        },

        "other_info": {
            "equipment": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "old treasure map",
                    "compass",
                    "set of excavation tools",
                    "magnifying glass",
                    "collection of unidentified relics"
                ]}]
            },
            "add_advantage_on": {
                "apply": "add",
                "expr": [{"const": [
                    "checks to estimate the value of an object",
                    "spotting hidden compartments"
                ]}]
            }
        }
    },
    "Fugitive from the law": {
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 1}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },

        "core_combat": {
            "initiative": {"apply": "add", "expr": [{"stat": "proficiency_bonus"}]}
        },

        "proficiencies": {
            "skills": {
                "apply": "add",
                "expr": [{"const": ["stealth", "survival", "deception"]}]
            }
        },

        "other_info": {
            "add_advantage_on": {
                "apply": "add",
                "expr": [{"const": [
                    "stealth",
                    "recognizing signs of surveillance"
                ]}]
            },
            "equipment": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "false identification papers",
                    "disguise kit",
                    "stolen map",
                    "hooded traveling cloak"
                ]}]
            },
            "other_physical_features": {
                "apply": "add",
                "expr": ["outlaw's cunning (can be used to reroll a failed stealth or deception check, 1/day, must use the new roll)"]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.0625}]}
        }
    },
    "Dream-chaser": {
        "ability_scores": {
            "charisma": {"apply": "add", "expr": [{"const": 1}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },

        "proficiencies": {
            "skills": {
                "apply": "add",
                "expr": [{"const": ["insight", "persuasion"]}]
            }
        },

        "other_info": {
            "add_advantage_on": {
                "apply": "add",
                "expr": [{"const": ["inspiring others"]}]
            }
        }
    },
    "Wandering artist": {
        "ability_scores": {
            "charisma": {"apply": "add", "expr": [{"const": 1}]},
            "dexterity": {"apply": "add", "expr": [{"const": 1}]}
        },

        "proficiencies": {
            "skills": {
                "apply": "add",
                "expr": [{"const": ["performance", "persuasion", "sleight of hand"]}]
            },
            "tools": {
                "apply": "add",
                "expr": [{"rd_choice": musical_instrument_list}]
            }
        },

        "other_info": {
            "equipment": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "artist's sketchbook",
                    "traveling paint set",
                    "collection of sketches",
                    "personal instrument case"
                ]}]
            },
            "add_advantage_on": {
                "apply": "add",
                "expr": [{"const": ["performing for an audience", "reading an audience"]}]
            }
        }
    },
    "Apostle of a Witch of Sin or Angel of Virtue": {
        "ability_scores": {
            "wisdom": {"apply": "add", "expr": [{"const": 1}]},
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },

        "proficiencies": {
            "skills": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "religion",
                    "insight",
                    "persuasion",
                    "intimidation"
                ]}]
            },
            "weapons": {
                "apply": "add",
                    "expr": [{"rd_choice": random_apostle_weapon}]
            }
        },

        "magic": {
            "magic_source": {
                "apply": "replace",
                "expr": [{"max": [
                    {"const": MagicSource.INNATE},
                    {"stat": "magic_source"}
                ]}]
            },
            "known_cantrips": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    cleric_cantrip_list,
                    warlock_cantrip_list
                ]}]
            },
            "known_spells": {
                "apply": "add",
                    "expr": [{"rd_choice": apostle_divine_spell_list}, {"rd_choice": apostle_divine_spell_list}]
            }
        },

        "other_info": {
            "add_advantage_on": {
                "apply": "add",
                "expr": [{"const": ["recognizing other's power level", "recognizing divine influence"]}]
            },
            "other_physical_features": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "divine mark: a visible mark associated with the deity",
                    "unnatural aura: a supernatural presence surrounding the creature",
                    "distinctive clothing: wears something proper only to an apostle"
                ]},
                {"const": ["divine blessing: can cast bless on themselves, 3/day, by performing a prayer"]}]
            },
            "overall_cr": {"apply": "add", "expr": [{"const": 15.00}]}
        }
    },
    "Former pirate": {
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 1}]},
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },

        "core_combat": {
            "speed_bonus": {
                "speed.walking": {
                    "apply": "add",
                    "expr": [{"const": 5}]
                }
            }
        },

        "proficiencies": {
            "skills": {
                "apply": "add",
                "expr": [{"const": ["acrobatics", "athletics", "deception"]}]
            },
            "weapons": {
                "apply": "add",
                "expr": [{"const": ["scimitar", "dagger", "hand crossbow"]}]
            }
        },

        "other_info": {
            "equipment": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "old pirate insignia",
                    "weathered nautical map",
                    "lucky coin",
                    "old ship's compass",
                    "treasure's map"
                ]}]
            },
            "add_advantage_on": {
                "apply": "add",
                "expr": [{"const": ["navigation at sea", "recognizing pirate customs"]}]
            }
        }
    },
    "Marked by the gods": {
        "ability_scores": {
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },

        "magic": {
            "magic_source": {
                "apply": "replace",
                "expr": [{"max": [
                    {"const": MagicSource.INNATE},
                    {"stat": "magic_source"}
                ]}]
            },
            "known_cantrips": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    {"rd_choice": cleric_cantrip_list},
                    {"rd_choice": wizard_cantrip_list},
                    {"rd_choice": warlock_cantrip_list}
                ]}]
            }
        },

        "other_info": {
            "resistances": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "radiant",
                    "necrotic",
                    "force",
                    "psychic",
                    "thunder"
                ]}]
            },
            "other_physical_features": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "divine birthmark: a supernatural mark associated with an unknown deity",
                    "glowing eyes: the eyes emit a faint supernatural light",
                    "holy scar: a mysterious symbol appeared on the body",
                    "moving sigil: a magical symbol subtly changes over time"
                ]},
                {"const": ("true sight", 60, "ft")}]
            },
            "overall_cr": {"apply": "add", "expr": [{"const": 0.125}]}
        }
    },
    "Bearer of a forbidden gift": {
        "ability_scores": {
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },

        "magic": {
            "magic_source": {
                "apply": "replace",
                "expr": [{"max": [
                    {"const": MagicSource.INNATE},
                    {"stat": "magic_source"}
                ]}]
            },
            "known_cantrips": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    {"rd_choice": wizard_cantrip_list},
                    {"rd_choice": warlock_cantrip_list}
                ]}]
            }
        },

        "other_info": {
            "add_advantage_on": {
                "apply": "add",
                "expr": [{"const": ["using or identifying forbidden magic"]}]
            },
            "other_physical_features": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    ("arcane scar", "a mark left by the forbidden power"),
                    ("unnatural aura", "the creature gives off a subtle supernatural presence"),
                    ("glowing veins", "faint supernatural light can be seen beneath the skin")
                ]}]
            }
        }
    },
    "Cursed bloodline": {
        "ability_scores": {
            "constitution": {"apply": "add", "expr": [{"const": 1}]}
        },

        "other_info": {
            "resistances": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "fire",
                    "cold",
                    "necrotic",
                    "poison",
                    "psychic"
                ]}]
            },
            "vulnerabilities": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "radiant",
                    "force",
                    "thunder"
                ]}]
            },
            "other_physical_features": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "cursed eyes: the eyes bear an inherited supernatural trait"
                    "ancestral mark: a distinctive mark shared by members of the bloodline"
                    "unnatural hair: hair with an unusual supernatural coloration"
                ]}]
            }
        }
    },
    "Chosen vessel": {
        "ability_scores": {
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },

        "magic": {
            "magic_source": {
                "apply": "replace",
                "expr": [{"max": [
                    {"const": MagicSource.INNATE},
                    {"stat": "magic_source"}
                ]}]
            },
            "known_cantrips": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    wizard_cantrip_list,
                    cleric_cantrip_list,
                    warlock_cantrip_list
                ]}]
            }
        },

        "other_info": {
            "add_advantage_on": {
                "apply": "add",
                "expr": [{"const": ["wisodm saving throws", "arcana"]}]
            },
            "other_physical_features": {
                "apply": "add",
                "expr":  [
                    "supernatural aura: mana sensitive creatures can perceive an unusual presence around the vessel",
                    "divine mark: a visible mark associated with a deity"
                ]
            },
            "overall_cr": {"apply": "add", "expr": [{"const": 0.25}]}
        }
    },
    "Oathbreaker": {
        "ability_scores": {
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },

        "core_combat": {
            "initiative": {"apply": "add", "expr": [{"stat": "proficiency_bonus"}]}
        },

        "proficiencies": {
            "skills": {
                "apply": "add",
                "expr": [{"const": ["intimidation", "insight"]}]
            },
            "weapons": {
                "apply": "add",
                "expr": [{"rd_choice": martial_weapon_list}]
            }
        },

        "other_info": {
            "equipment": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "broken oath token",
                    "defaced insignia",
                    "piece of former uniform"
                ]}]
            },
            "add_disadvantage_on": {
                "apply": "add",
                "expr": [{"const": ["interactions with lawful people"]}]
            }
        }
    },
    "Former apprentice": {
        "ability_scores": {
            "intelligence": {"apply": "add", "expr": [{"const": 1}]}
        },

        "proficiencies": {
            "skills": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "arcana",
                    "investigation",
                    "insight",
                    "perception"
                ]}]
            },
            "tools": {
                "apply": "add",
                "expr": [{"rd_choice": random_toolkit_list}]
            }
        },

        "other_info": {
            "equipment": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "old apprenticeship notes",
                    "unfinished project",
                    "apprenticeship certificate"
                ]}]
            },
            "add_advantage_on": {
                "apply": "add",
                "expr": [{"const": ["learning from an experienced teacher", "identifying the work of a trained craftsman"]}]
            }
        }
    },
    "Forgotten inventor": {
        "ability_scores": {
            "intelligence": {"apply": "add", "expr": [{"const": 2}]}
        },

        "proficiencies": {
            "skills": {
                "apply": "add",
                "expr": [{"const": ["investigation", "arcana"]}]
            },
            "tools": {
                "apply": "add",
                "expr": [{"rd_choice": random_toolkit_list}]
            }
        },

        "other_info": {
            "equipment": {
                "apply": "add",
                "expr": [
                    {"rd_choice": random_gadget},
                    {"rd_choice": random_gadget},
                    {"rd_choice": random_magical_charms}
                ]
            },
            "add_advantage_on": {
                "apply": "add",
                "expr": [{"const": ["repairing objects", "understanding experimental technology"]}]
            },
            "overall_cr": {"apply": "add", "expr": [{"const": 0.125}]}
        }
    },
    "Forbidden scholar": {
        "ability_scores": {
            "intelligence": {"apply": "add", "expr": [{"const": 1}]}
        },

        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["arcana", "history"]}]}
        },

        "magic": {
            "magic_source": {
                "apply": "replace",
                "expr": [{"max": [
                    {"const": MagicSource.LEARNED},
                    {"stat": "magic_source"}
                ]}]
            },
            "known_spells": {
                "apply": "add",
                "expr": [{"rd_choice": first_level_spell}, {"rd_choice": first_level_spell}]
            },
            "spell_slots": {
                "spell_slots.1": {"apply": "add", "expr": [{"const": 2}]}
            },
            "known_cantrips": {
                "apply": "add",
                "expr": [{"rd_choice": wizard_cantrip_list}]
            }  
        },

        "other_info": {
            "equipment": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "forbidden manuscript",
                    "cursed spellbook",
                    "encoded research notes"
                ]}]
            },
            "overall_cr": {"apply": "add", "expr": [{"const": 0.125}]}
        }
    },
    "Disillusioned hero": {
        "ability_scores": {
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },

        "core_combat": {
            "initiative": {"apply": "add", "expr": [{"stat": "wisdom_mod"}]}
        },

        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["insight", "survival"]}]},
            "weapons": {"apply": "add", "expr": [{"rd_choice": martial_weapon_list}]}
        },

        "other_info": {
            "equipment": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "old hero's medal",
                    "damaged adventurer's badge"
                ]},
                {"stat": "weapons"}]
            }
        }
    },
    "Arcane researcher": {
        "ability_scores": {
            "intelligence": {"apply": "add", "expr": [{"const": 1}]}
        },

        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["arcana", "investigation"]}]},
            "tools": {"apply": "add", "expr": [{"rd_choice": random_toolkit_list}]}
        },

        "magic": {
            "magic_source": {
                "apply": "replace",
                "expr": [{"max": [
                    {"const": MagicSource.LEARNED},
                    {"stat": "magic_source"}
                ]}]
            },
            "known_spells": {
                "apply": "add",
                "expr": [{"rd_choice": first_level_spell}, {"rd_choice": first_level_spell}, {"rd_choice": second_level_spell}]
            },
            "spell_slots": {
                "spell_slots.1": {"apply": "add", "expr": [{"const": 2}]},
                "spell_slots.2": {"apply": "add", "expr": [{"const": 1}]}
            },
            "known_cantrips": {
                "apply": "add",
                "expr": [{"rd_choice": wizard_cantrip_list}, {"rd_choice": wizard_cantrip_list}]
            }
        },
        "other_info": {
            "equipment": {
                "apply": "add",
                "expr": [
                    "collection of magical samples",
                    "detailed spellbook"
                ]
            },
            "add_advantage_on": {
                "apply": "add",
                "expr": [{"const": "arcana"}]
            },
            "overall_cr": {"apply": "add", "expr": [{"const": 0.25}]}
        }
    },
    "Street prophet": {
        "ability_scores": {
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },

        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["insight", "persuasion"]}]}
        },

        "magic": {
            "magic_source": {
                "apply": "replace",
                "expr": [{"max": [
                    {"const": MagicSource.INNATE},
                    {"stat": "magic_source"}
                ]}]
            },
            "known_cantrips": {
                "apply": "add",
                "expr": [{"rd_choice": cleric_cantrip_list}]
            }
        },

        "other_info": {
            "equipment": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "worn prophetic scroll",
                    "collection of street prophecies",
                    "weathered divination tools"
                ]}]
            },
            "other_physical_features": {
                "apply": "add",
                "expr": [{
                    "const": "prophetic intuition (free 1/day, after observing a creature for at least 1 minute, the prophet can discern whether that creature intends to harm them in the near future)"
                }]
            },
            "add_advantage_on": {
                "apply": "add",
                "expr": [{"const": [
                    "attracting a crowd",
                    "religion"
                ]}]
            },
            "overall_cr": {"apply": "add", "expr": [{"const": 0.125}]}
        }
    },
    "Fallen priest/priestess": {
        "ability_scores": {
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },

        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["religion", "insight"]}]},
            "weapons": {"apply": "add", "expr": [{"rd_choice": simple_weapon_list}]}
        },

        "magic": {
            "magic_source": {
                "apply": "replace",
                "expr": [{"max": [
                    {"const": MagicSource.INNATE},
                    {"stat": "magic_source"}
                ]}]
            },
            "known_cantrips": {
                "apply": "add",
                "expr": [{"rd_choice": cleric_cantrip_list}]
            },
            "known_spells": {
                "apply": "add",
                "expr": [{"rd_choice": [{"multiply": [cleric_spell_list, first_level_spell]}]},
                         {"rd_choice": [{"multiply": [cleric_spell_list, first_level_spell]}]},
                         {"rd_choice": [{"multiply": [cleric_spell_list, second_level_spell]}]}]
            },
            "spell_slots": {
                "spell_slots.1": {"apply": "add", "expr": [{"const": 2}]},
                "spell_slots.2": {"apply": "add", "expr": [{"const": 1}]}
            }
        },

        "other_info": {
            "equipment": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "defaced holy symbol",
                    "old prayer book",
                    "broken ceremonial staff",
                    "religious vestments"
                ]}]
            },
            "overall_cr": {"apply": "add", "expr": [{"const": 0.325}]}
        }
    },
    "Exiled seer": {
        "ability_scores": {
            "wisdom": {"apply": "add", "expr": [{"const": 2}]}
        },

        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["insight", "perception"]}]}
        },

        "magic": {
            "magic_source": {
                "apply": "replace",
                "expr": [{"max": [
                    {"const": MagicSource.INNATE},
                    {"stat": "magic_source"}
                ]}]
            },
            "known_cantrips": {
                "apply": "add",
                "expr": [{"rd_choice": wizard_cantrip_list}, {"rd_choice": cleric_cantrip_list}]
            },
            "known_spells": {
                "apply": "add",
                "expr": [{"rd_choice": [{"multiply": [wizard_spell_list, first_level_spell]}]},
                         {"rd_choice": [{"multiply": [cleric_spell_list, first_level_spell]}]}]
            },
            "spell_slots": {
                "spell_slots.1": {"apply": "add", "expr": [{"const": 2}]}
            }
        },

        "other_info": {
            "equipment": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "oracle's blindfold",
                    "crystal divination stone",
                    "weathered divination cards"
                ]}]
            },
            "other_physical_features": {
                "apply": "add",
                "expr": [{
                    "const": "premonition (free 1/day, when the seer or a creature they can see within 30 feet makes an attack roll, ability check, or saving throw, the seer can change the immediate outcome and add or subtract 1d4 from the roll)"
                }]
            },
            "add_advantage_on": {
                "apply": "add",
                "expr": [{"const": [
                    "interpreting omens",
                    "recognizing supernatural signs"
                ]}]
            },
            "overall_cr": {"apply": "add", "expr": [{"const": 0.25}]}
        }
    },
    "Defector spy": {
        "ability_scores": {
            "dexterity": {"apply": "add", "expr": [{"const": 1}]}
        },

        "core_combat": {
            "initiative": {"apply": "add", "expr": [{"stat": "dexterity_mod"}]}
        },

        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["deception", "stealth", "insight"]}]},
            "tools": {"apply": "add", "expr": [{"rd_choice": random_toolkit_list}, {"const": "thieve's tools"}]}
        },

        "other_info": {
            "equipment": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "forged identity papers",
                    "coded message"
                ]}]
            },
            "other_physical_features": {
                "apply": "add",
                "expr": [{
                    "const": "dead drop (after observing a location for 1 minute, the spy can identify a reasonably secure place nearby where a Small object could be hidden or retrieved without notice)"
                }]
            },
            "add_advantage_on": {
                "apply": "add",
                "expr": [{"const": [
                    "recognizing surveillance",
                    "identifying secret signals",
                    "maintaining a false identity in social interactions"
                ]}]
            }
        }
    },
    "Witch-kin outcast": {
        "ability_scores": {
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },

        "magic": {
            "magic_source": {
                "apply": "replace",
                "expr": [{"max": [
                    {"const": MagicSource.INNATE},
                    {"stat": "magic_source"}
                ]}]
            },
            "known_cantrips": {
                "apply": "add",
                "expr": [{"rd_choice": wizard_cantrip_list},
                         {"rd_choice": warlock_cantrip_list},
                         {"rd_choice": warlock_cantrip_list}]
            },
            "known_spells": {
                "apply": "add",
                "expr": ["witch bolt (free 3/day)", "hex (free 1/day)", "witch's mark (free at will)", "charm person (free 3/day)",
                         "hold person (free 1/day)", "summon familiar (free at will)", "detect magic (free at will)",
                         "invisibility (free 1/day)", "true seeing (free 1/day)", "polymorph (free 1/day)", "fireball (free 1/day)"]
                }
        },

        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["arcana", "intimidation"]}]}
        },

        "other_info": {
            "other_physical_features": {
                "apply": "add",
                "expr": [{
                    "const": "witch-touched (the outcast can sense the presence of supernatural creatures within 30 feet, although they cannot determine the creature's exact nature)"
                }]
            },
            "equipment": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "black candle",
                    "small ritual knife"
                ]},
                {"rd_choice": random_magical_charms},
                {"rd_choice": sentient_item_list}]
            },
            "overall_cr": {"apply": "add", "expr": [{"const": 1.75}]}
        }
    },
    "Mercenary idealist": {
        "ability_scores": {
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },

        "core_combat": {
            "initiative": {"apply": "add", "expr": [{"stat": "charisma_mod"}]}
        },

        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["persuasion", "survival"]}]},
            "weapons": {"apply": "add", "expr": [{"rd_choice": martial_weapon_list}]}
        },

        "other_info": {
            "equipment": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "old mercenary contract",
                    "mercenary company token"
                ]},
                {"rd_choice": [{"stat": "weapons"}]}]
            },
            "other_physical_features": {
                "apply": "add",
                "expr": [{
                    "const": "rallying conviction (once per long rest, when an ally within 30 feet fails a saving throw against being frightened, the mercenary can use a reaction to allow that ally to reroll the saving throw)"
                }]
            },
            "add_advantage_on": {
                "apply": "add",
                "expr": [{"const": [
                    "negotiating contracts",
                    "recognizing mercenary tactics",
                    "persuasion to uphold an agreement"
                ]}]
            },
            "overall_cr": {"apply": "add", "expr": [{"const": 0.125}]}
        }
    },
    "Reluctant hero": {
        "ability_scores": {
            "constitution": {"apply": "add", "expr": [{"const": 1}]}
        },

        "core_combat": {
            "initiative": {"apply": "add", "expr": [{"stat": "proficiency_bonus"}]}
        },

        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["survival", "insight"]}]},
            "weapons": {"apply": "add", "expr": [{"rd_choice": martial_weapon_list}]}
        },

        "other_info": {
            "equipment": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "damaged hero's insignia",
                    "keepsake from someone they saved",
                    "worn traveling cloak"
                ]},
                {"rd_choice": [{"stat": "weapons"}]}]
            },
            "other_physical_features": {
                "apply": "add",
                "expr": [{
                    "const": "last resort (once per long rest, when the hero is reduced to 0 HP but not killed outright, they can immediately make one weapon attack before falling unconscious)"
                }]
            },
            "add_advantage_on": {
                "apply": "add",
                "expr": [{"const": [
                    "protecting civilians",
                    "recognizing immediate danger to others"
                ]}]
            },
            "overall_cr": {"apply": "add", "expr": [{"const": 0.125}]}
        }
    },
    "Traitor turned savior": {
        "ability_scores": {
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },

        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["deception", "insight", "stealth"]}]},
            "weapons": {"apply": "add", "expr": [{"rd_choice": martial_weapon_list}]}
        },

        "other_info": {
            "equipment": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "old traitor's insignia",
                    "stolen document from their former faction",
                    "damaged former uniform",
                    "keepsake from the person they betrayed"
                ]},
                {"rd_choice": [{"stat": "weapons"}]}]
            },
            "other_physical_features": {
                "apply": "add",
                "expr": [{
                    "const": "redemption (once per long rest, when an ally within 30 feet is reduced to 0 HP, the traitor can use a reaction to move up to half their speed toward that ally without provoking opportunity attacks)"
                }]
            },
            "add_advantage_on": {
                "apply": "add",
                "expr": [{"const": [
                    "insight"
                ]}]
            }
        }
    },
    "Doom-bound wanderer": {
        "ability_scores": {
            "constitution": {"apply": "add", "expr": [{"const": 1}]},
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },

        "core_combat": {
            "initiative": {"apply": "add", "expr": [{"const": 1}]}
        },

        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["survival", "perception"]}]}
        },

        "other_info": {
            "equipment": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "map covered in ominous markings",
                    "object associated with a coming disaster",
                    "journal recording signs of the impending doom"
                ]}]
            },
            "other_physical_features": {
                "apply": "add",
                "expr": [{
                    "const": "doomed resilience (once per long rest, when the wanderer fails a death saving throw, they can turn the failure into a success)"
                }]
            },
            "add_advantage_on": {
                "apply": "add",
                "expr": [{"const": [
                    "investigation and insight to search for signs of impending disasters",
                    "survival",
                    "identifying places associated with their prophecy"
                ]}]
            }
        }
    },
    "Revolution's spark": {
        "ability_scores": {
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },

        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["persuasion", "deception"]}]}
        },

        "other_info": {
            "equipment": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "revolutionary pamphlet",
                    "coded list of supporters",
                    "homemade protest banner"
                ]}]
            },
            "other_physical_features": {
                "apply": "add",
                "expr": [{
                    "const": "rallying speech (once per long rest, the revolutionary can spend 1 minute addressing up to 10 willing creatures; for the next hour, those creatures have advantage on saving throws against being frightened)"
                }]
            },
            "add_advantage_on": {
                "apply": "add",
                "expr": [{"const": [
                    "persuasion with people to resist an oppressive authority",
                    "recognizing signs of civil unrest"
                ]}]
            }
        }
    },
    "Runaway noble child": {
        "ability_scores": {
            "charisma": {"apply": "add", "expr": [{"const": 1}]}
        },

        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["history", "persuasion"]}]},
            "tools": {"apply": "add", "expr": [{"rd_choice": random_toolkit_list},
                                               {"rd_choice": musical_instrument_list}]}
        },

        "other_info": {
            "equipment": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "family signet ring",
                    "expensive but worn clothing",
                    "small piece of inherited jewelry"
                ]},
                {"rd_choice": [{"stat": "tools"}]}]
            }
        }
    },
    "Monster in humanoid form": {
        "ability_scores": {
            "strength": {"apply": "add", "expr": [{"const": 1}]},
            "constitution": {"apply": "add", "expr": [{"const": 1}]}
        },

        "core_combat": {
            "hp": {"apply": "add", "expr": [{"stat": "strength_mod"}]}
        },

        "other_info": {
            "other_physical_features": {
                "apply": "add",
                "expr": [{"rd_choice": lycantrope_natural_weapons_list},
                         {"rd_choice": [("darkvision", 60, "ft"), ("darkvision", 120, "ft"),
                                        ("darkvision (underground only)", 180, "ft"), ("tremorsense", 30, "ft"),
                                        ("blindsight", 10, "ft"), ("blindsight", 30, "ft"), ("true sight", 10, "ft"),
                                        ("echolocation", 30, "ft"), ("magic vision", 30, "ft"), ("magnetosense", 30, "ft")]}]
            },
            "resistances": {
                "apply": "add",
                "expr": [{"rd_choice": random_damage_type_list}]
            },
            "add_advantage_on": {
                "apply": "add",
                "expr": [{"const": 
                    "survival checks done for tracking by scent"
                }]
            },
            "overall_cr": {"apply": "add", "expr": [{"const": 0.25}]}
        }
    },
    "Survivor of a fallen city": {
        "ability_scores": {
            "constitution": {"apply": "add", "expr": [{"const": 1}]}
        },

        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["survival", "investigation"]}]}
        },

        "other_info": {
            "equipment": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "fragment of a fallen city's map",
                    "keepsake from a fallen city",
                    "damaged city insignia",
                    "piece of masonry from the ruins"
                ]}]
            },
            "other_physical_features": {
                "apply": "add",
                "expr": [{
                    "const": "disaster survivor (the survivor has advantage on saving throws against environmental hazards and natural disasters they have previously experienced)"
                }]
            }
        }
    },
    "Bearer of ancestral guilt": {
        "ability_scores": {
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },

        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["history", "insight"]}]}
        },

        "other_info": {
            "equipment": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "ancestral heirloom",
                    "family record of past deeds",
                    "portrait of an ancestor"
                ]}]
            },
            "other_physical_features": {
                "apply": "add",
                "expr": [{
                    "const": "burden of the past (the bearer can recognize the family, organization, or culture associated with their ancestors' wrongdoing when confronted with its symbols or records)"
                }]
            },
            "add_advantage_on": {
                "apply": "add",
                "expr": [{"const": [
                    "recognizing family histories"
                ]}]
            }
        }
    },
    "Last of their order": {
        "ability_scores": {
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },

        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["history", "perception"]}]},
            "weapons": {"apply": "add", "expr": [{"rd_choice": martial_weapon_list}]}
        },

        "other_info": {
            "equipment": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "order insignia",
                    "last surviving copy of their order's records",
                    "ceremonial item of their order"
                ]},
                {"rd_choice": [{"stat": "weapons"}]}]
            },
            "other_physical_features": {
                "apply": "add",
                "expr": [{
                    "const": "last tradition (the survivor retains one minor technique of their extinct order; once per long rest, they can use it to gain advantage on one attack roll, ability check, or saving throw)"
                }]
            }
        }
    },
    "Haunted war veteran": {
        "ability_scores": {
            "constitution": {"apply": "add", "expr": [{"const": 1}]}
        },

        "core_combat": {
            "initiative": {"apply": "add", "expr": [{"stat": "proficiency_bonus"}]}
        },

        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["perception", "survival", "intimidation"]}]},
            "weapons": {"apply": "add", "expr": [{"rd_choice": martial_weapon_list}]}
        },

        "other_info": {
            "equipment": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "war trophy",
                    "old military insignia",
                    "damaged weapon from the war",
                    "letter/photo from a fallen comrade"
                ]},
                {"rd_choice": [{"stat": "weapons"}]}]
            },
            "other_physical_features": {
                "apply": "add",
                "expr": [{
                    "const": "battle reflexes (the veteran cannot be surprised while conscious unless incapacitated)"
                }]
            },
            "add_advantage_on": {
                "apply": "add",
                "expr": [{"const": [
                    "identifying an ambush",
                    "recognizing the aftermath of battle, skirmish or fight"
                ]}]},
            "overall_cr": {"apply": "add", "expr": [{"const": 0.25}]}
            }
        },
    "Reformed cultist": {
        "ability_scores": {
            "wisdom": {"apply": "add", "expr": [{"const": 1}]}
        },

        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["religion", "deception", "insight"]}]}
        },

        "other_info": {
            "equipment": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "defaced cult symbol",
                    "stolen cult scripture",
                    "ritual object they kept after leaving",
                    "coded list of former cult members"
                ]}]
            },
        }
    },
    "Seeker of the First Flame": {
        "ability_scores": {
            "wisdom": {"apply": "add", "expr": [{"const": 1}]},
            "intelligence": {"apply": "add", "expr": [{"const": 1}]}
        },

        "magic": {
            "magic_source": {
                "apply": "replace",
                "expr": [{"max": [
                    {"const": MagicSource.INNATE},
                    {"stat": "magic_source"}
                ]}]
            },
            "known_cantrips": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    {"rd_choice": wizard_cantrip_list},
                    {"rd_choice": cleric_cantrip_list},
                    {"rd_choice": warlock_cantrip_list}
                ]}]
            }
        },

        "proficiencies": {
            "skills": {"apply": "add", "expr": [{"const": ["arcana", "religion", "history"]}]}
        },

        "other_info": {
            "equipment": {
                "apply": "add",
                "expr": [{"rd_choice": [
                    "fragment of an ancient, broken spell scroll about the First Flame",
                    "charred relic",
                    "map marking forgotten ruins",
                    "ancient text concerning the First Flame"
                ]},
                {"rd_choice": random_magical_charms}]
            },
            "add_advantage_on": {
                "apply": "add",
                "expr": [{"const": [
                    "interpreting references to the First Flame"
                ]}]
            }
        }
    }
}


# debugger list
debugger = {
    "const_number": {
        "apply": "replace",
        "expr": [{"const": 42}]
    },

    "const_tuple": {
        "apply": "replace",
        "expr": [{"const": ("darkvision", 60, "ft")}]
    },

    "add_numbers": {
        "apply": "replace",
        "expr": [{"add": [2, 4, 6]}]
    },

    "add_with_stat": {
        "apply": "replace",
        "expr": [{"add": [{"stat": "dexterity"}, 2]}]
    },

    "multiply_numbers": {
        "apply": "replace",
        "expr": [{"multiply": [2, 3]}]
    },

    "multiply_string": {
        "apply": "replace",
        "expr": [{"multiply": ["ha", 3]}]
    },

    "divide_numbers": {
        "apply": "replace",
        "expr": [{"divide": [100, 4]}]
    },

    "divide_by_zero": {
        "apply": "replace",
        "expr": [{"divide": [10, 0]}]  # tests error handling or guard logic
    },

    "max_min_mix": {
        "apply": "replace",
        "expr": [{"max": [{"const": 3}, {"const": 5}, {"min": [1, 2]}]}]
    },

    "rd_choice_test": {
        "apply": "replace",
        "expr": [{"rd_choice": [["a", "b"], ["c"], ["d", "e"]]}]
    },

    "list_constant": {
        "apply": "replace",
        "expr": [{"const": ["longsword", "shortsword"]}]
    },

    "enum_replace": {
        "apply": "replace",
        "expr": [{"const": Size.SMALL}]
    },

    "apply_add_to_stat": {
        "apply": "add",
        "expr": [{"const": 2}]
    },

    "apply_multiply_to_stat": {
        "apply": "multiply",
        "expr": [{"const": 2}]
    },

    # nested arithmetic: multiply(level * 2) + (10 / max(proficiency_bonus,1)) + min(3,5)
    "nested_arithmetic": {
        "apply": "replace",
        "expr": [
            {
                "add": [
                    {"multiply": [{"const": 2}, {"stat": "level"}]},
                    {"divide": [{"const": 10}, {"max": [{"stat": "proficiency_bonus"}, {"const": 1}]}]},
                    {"min": [3, {"const": 5}]}
                ]
            }
        ]
    },

    # nested rd_choice: choices themselves are expressions (and nested rd_choice)
    "rd_choice_nested": {
        "apply": "replace",
        "expr": [
            {
                "rd_choice": [
                    {"add": [1, 2]},                        # one choice evaluates to 3
                    {"rd_choice": [                         # another choice picks between 4 and an expression
                        {"const": 4},
                        {"multiply": [3, {"stat": "level"}]}
                    ]},
                    {"const": 5}
                ]
            }
        ]
    },

    # list-of-tuples merging: two darkvision entries (60 vs 120) to test tuple reduction behavior
    "tuple_list_merge": {
        "apply": "replace",
        "expr": [
            {
                "add": [
                    ("darkvision", 60, "ft"),
                    ("darkvision", 120, "ft"),
                    ("hold breath", 10, "minutes"),
                    ("darkvision (underground only)", 180, "ft")
                ]
            }
        ]
    },

    # list intersection semantics: multiplying two lists should keep only common items
    "list_intersection_multiply": {
        "apply": "replace",
        "expr": [
            {
                "multiply": [
                    {"const": ["longsword", "axe", "bow"]},
                    {"const": ["axe", "bow", "dagger"]}
                ]
            }
        ]
    },

    # string multiplication & concatenation like "ha" * 3
    "string_multiply": {
        "apply": "replace",
        "expr": [
            {"multiply": [{"const": "ha"}, {"const": 3}]}
        ]
    },

    # max with enum: used in many places to elevate magic_source (enum mixing)
    "max_enum_with_stat": {
        "apply": "replace",
        "expr": [
            {"max": [{"const": MagicSource.INNATE}, {"stat": "magic_source"}]}
        ]
    },

    # complex spell-slot derived expression: use divide & max to avoid zero-division
    "derived_spell_slots_half": {
        "apply": "replace",
        "expr": [
            {
                "divide": [
                    {"stat": "spell_slots.1"},
                    {"max": [{"const": 1}, {"const": 2}, {"const": 2}]}
                ]
            }
        ]
    },

    # mixed-type add: list + list + single item (checks list concatenation / merging behavior)
    "mixed_list_add_and_rdchoice": {
        "apply": "replace",
        "expr": [
            {
                "add": [
                    {"const": "shortsword"},
                    {"const": ["shield", "dagger"]},
                    {"rd_choice": [["boomerang"], ["spear"], ["dagger"]]}
                ]
            }
        ]
    },

    # guardable divide by zero path: use max/min to ensure a nonzero denominator,
    # but still allow test of branch that would have divided by zero if unguarded
    "guarded_divide_by_zero": {
        "apply": "replace",
        "expr": [
            {
                "divide": [
                    {"const": 100},
                    {"max": [{"const": 0}, {"const": 1}]}
                ]
            }
        ]
    },

    # deeply nested expression combining most ops (add, multiply, rd_choice, min, max)
    "deeply_nested_stress": {
        "apply": "replace",
        "expr": [
            {
                "add": [
                    {"multiply": [
                        {"add": [2, {"stat": "level"}]},
                        {"rd_choice": [2, 3, {"const": 4}]}
                    ]},
                    {"min": [
                        {"max": [ {"const": 1}, {"stat": "proficiency_bonus"} ]},
                        {"const": 5}
                    ]},
                    {"rd_choice": [
                        {"const": ("darkvision", 60, "ft")},
                        {"const": ("darkvision", 30, "ft")}
                    ]}
                ]
            }
        ]
    },

    # string shrink: probabilistic retention of characters using inverse probability (1/factor)
    "string_shrink": {
        "apply": "replace",
        "expr": [{"divide": [{"const": "shield"}, {"const": 2}]}]
    },

    # single list passthrough: divide with a single list should return that list unchanged
    "single_list_passthrough": {
        "apply": "replace",
        "expr": [{"divide": [{"const": ["longsword", "shortsword", "axe"]}]}]
    },

    # list complement basic: common element 'b' should be removed from both lists -> expect [['a','c'], ['d']]
    "list_complement_basic": {
        "apply": "replace",
        "expr": [{"divide": [{"const": ["a", "b", "c"]}, {"const": ["b", "d"]}]}]
    },

    # list-of-lists complement:
    # shared = ["axe","bow"] -> expect [['longsword'], ['spear']]
    "list_of_lists_flatten": {
        "apply": "replace",
        "expr": [{"divide": [{"const": ["longsword", "axe", "bow"]}, {"const": ["axe", "bow", "spear"]}]}]
    },

    # tuple division: tuple format here uses numeric-first (val, type, measure)
    # (120, "darkvision", "ft") divided by 2 -> (60, "darkvision", "ft")
    "tuple_division": {
        "apply": "replace",
        "expr": [{"divide": [{"const": (120, "darkvision", "ft")}, {"const": 2}]}]
    },

    # guard divide by zero: divisor contains a zero -> should be handled/guarded
    "divide_by_zero_guard": {
        "apply": "replace",
        "expr": [{"divide": [{"const": 100}, {"const": 0}]}]
    },

    # mixed: two lists + numeric factor - ensures lists complement is computed correctly even with numeric operand
    # lists: ["a","b","c"] and ["b","c","d"], numeric factor 2 -> shared ["b","c"] -> result ['a', 'd']
    "mixed_lists_and_number": {
        "apply": "replace",
        "expr": [{"divide": [{"const": ["a", "b", "c"]}, {"const": ["b", "c", "d"]}, {"const": 2}]}]
    },

    # rd_choice used inside divide: rd_choice returns one list (or element) and divide logic must handle it
    "rd_choice_inside_divide": {
        "apply": "replace",
        "expr": [{"divide": [{"rd_choice": [{"const": ["x", "y"]}, {"const": ["y", "z"]}]}, {"const": ["y"]}]}]
    },

    # deeper nested: mixture of expressions, min/max used to produce a non-zero divisor
    "nested_divide_guarded": {
        "apply": "replace",
        "expr": [{"divide": [
            {"const": 200},
            {"max": [{"const": 0}, {"min": [ {"const": 0}, {"const": 1} ] }, {"const": 1}]}
        ]}]
    }
}
