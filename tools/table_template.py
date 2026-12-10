LANG_CODE = 'de_DE'

# Translation table for one world. Copy next to your work folder, fill in, then:
#   python tools/mcworld.py build <world>.mcworld --work work --table this.py --out ...
# Values may use %1 for a line break (as in the original file) and must keep the
# same number of %1 placeholders as the source string.

# Keys from the world's resource pack / texts/*.lang, taken over from scan.json.
LANG = {
    # 'auto.npc.name.0': 'Sandkiste A',
    # 'auto.npc.interact.0': 'Wie groß ist das Volumen dieser Sandkiste?',
}

# Whole strings stored inside entity NBT (CustomName, RawtextName, Actions, ...).
# The record is re-serialised, so every length prefix stays correct.
NBT_STRINGS = {
    # 'Robert Flexington': 'Robert Flexstein',
}

# Substrings inside entity NBT strings – for text baked into commands such as
# 'title @p title Not Yet'.
NBT_SUBSTRINGS = {
    # 'title @p title Not Yet': 'title @p title Noch nicht',
}

# Signs and chalkboards that live in the chunk data (block entities, no lang
# file reaches them).  Take the texts verbatim from scan.json / the scan output.
#
#   * line breaks: write "Schildzeile 1\nSchildzeile 2" with \n - the script
#     writes them back with the CRLF the sign used (both forms are accepted)
#   * a sign has four lines; keep the same number of lines, or the text runs over
#   * neighbouring fields (FilteredText) are matched by the same text
#   * any length is fine: the block entity is re-serialised, the chunk itself is
#     not touched
BLOCK_ENTITY = {
    # 'Dump Lava Here\n<<---  --->>\nExamine\nListen':
    #     'Lava hier hinein\n<<---  --->>\nBeobachten\nHören',
    # 'Cave 1\n2 Meters\nDeep': 'Höhle 1\n2 Meter\ntief',
}

# Substrings inside block entity strings (rarely needed - whole texts are normal).
BLOCK_ENTITY_SUBSTRINGS = {
}

# Optional: byte replacement anywhere in the database, also inside chunk data.
# Only possible while the byte length stays equal - use BLOCK_ENTITY for signs.
RAW_EQUAL = {
    # 'ABC': 'XYZ',
}

# Text inside the world's packs: behavior_packs/**/*.mcfunction and education.json.
# Each entry must be found at least once, otherwise build stops with an error.
# Typical use: code-builder URLs (education.json + 'codebuilder navigate' lines).
PACK_TEXT = {
    # 'inGame=1': 'inGame=1&lang=de',
}

WORLD_NAME = ''      # shown in the world list (level.dat + levelname.txt)
PACK_NAME = ''       # pack name inside the .mcworld
