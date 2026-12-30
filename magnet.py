#!/usr/bin/env python3
"""Magnet window positions via Alfred: `mag top left`, `mag max`, ..."""
import json, os, subprocess, sys

# name -> (aliases, key code or char, is_key_code)
POSITIONS = [
    ("Left", ["left", "l"], 123, True),
    ("Right", ["right", "r"], 124, True),
    ("Top", ["top", "t"], 126, True),
    ("Bottom", ["bottom", "b"], 125, True),
    ("Top Left", ["top left", "topleft", "tl"], "u", False),
    ("Top Right", ["top right", "topright", "tr"], "i", False),
    ("Bottom Left", ["bottom left", "bottomleft", "bl"], "j", False),
    ("Bottom Right", ["bottom right", "bottomright", "br"], "k", False),
    ("Left Third", ["left third", "l3"], "d", False),
    ("Center Third", ["center third", "centre third", "c3"], "f", False),
    ("Right Third", ["right third", "r3"], "g", False),
    ("Left Two Thirds", ["left two thirds", "l23"], "e", False),
    ("Center Two Thirds", ["center two thirds", "centre two thirds", "c23"], "r", False),
    ("Right Two Thirds", ["right two thirds", "r23"], "t", False),
    ("Maximize", ["maximize", "maximise", "max", "full"], 36, True),
    ("Center", ["center", "centre", "c"], "c", False),
    ("Restore", ["restore"], 51, True),
]

SLOTS = 5  # custom commands set in Configure Workflow
ALL_MODS = [("control", ["control", "ctrl", "\u2303"]), ("option", ["option", "opt", "alt", "\u2325"]),
            ("command", ["command", "cmd", "\u2318"]), ("shift", ["shift", "\u21e7"])]
KEY_CODES = {"left": 123, "\u2190": 123, "right": 124, "\u2192": 124, "down": 125, "\u2193": 125,
             "up": 126, "\u2191": 126, "return": 36, "enter": 36, "\u21a9": 36, "space": 49,
             "delete": 51, "\u232b": 51, "tab": 48}

def parse_shortcut(text):
    """'ctrl+opt+s' or '\u2303\u2325S' -> (key, is_key_code, modifiers), or None if not understood."""
    rest = text.lower().replace("+", " ").strip()
    mods = []
    found = True
    while found:
        found = False
        for mod, words in ALL_MODS:
            for word in words:
                # a word must be followed by a separator; a symbol need not be
                if rest.startswith(word) and (not word.isascii() or rest[len(word):len(word) + 1] in (" ", "-")):
                    rest = rest[len(word):].lstrip()
                    if rest.startswith("-") and len(rest) > 1:  # "cmd-s", but a lone "-" is the key
                        rest = rest[1:].lstrip()
                    if mod not in mods:
                        mods.append(mod)
                    found = True
    if not set(mods) & {"control", "option", "command"}:
        return None
    if rest in KEY_CODES:
        return KEY_CODES[rest], True, mods
    if len(rest) == 1 and rest in "abcdefghijklmnopqrstuvwxyz0123456789-=[];,./`":
        return rest, False, mods
    return None

def custom_commands():
    """(name, shortcut text) for each slot that is filled in."""
    pairs = [(os.environ.get("custom%d_name" % i, "").strip(), os.environ.get("custom%d_keys" % i, "").strip())
             for i in range(1, SLOTS + 1)]
    return [(n, k) for n, k in pairs if n and k]

def press(key, is_code, mods=("control", "option")):
    what = "key code %d" % key if is_code else 'keystroke "%s"' % key
    using = ", ".join("%s down" % m for m in mods)
    script = 'tell application "System Events" to %s using {%s}' % (what, using)
    subprocess.run(["osascript", "-e", script], check=False)

def main(argv):
    cmd = argv[1] if len(argv) > 1 else ""
    query = " ".join(argv[2:]).strip().lower()
    if cmd == "list":
        items = []
        for name, aliases, key, is_code in POSITIONS:
            if query and query not in name.lower() and not any(query in a for a in aliases):
                continue
            items.append({"uid": name, "title": name, "subtitle": "Magnet: move window to %s" % name,
                          "arg": name, "valid": True,
                          "icon": {"path": "icons/%s.png" % name.lower().replace(" ", "-")},
                          "match": name.lower() + " " + " ".join(aliases)})
        for name, keys in custom_commands():
            if query and query not in name.lower():
                continue
            ok = parse_shortcut(keys) is not None
            items.append({"uid": "custom " + name, "title": name,
                          "subtitle": "Magnet custom command (%s)" % keys if ok
                                      else "Shortcut not understood: %s. Try ctrl+opt+s" % keys,
                          "arg": name, "valid": ok, "icon": {"path": "icons/custom.png"},
                          "match": name.lower()})
        print(json.dumps({"items": items or [{"title": "No matching position", "valid": False}]}))
    elif cmd == "go":
        for name, aliases, key, is_code in POSITIONS:
            if query == name.lower() or query in aliases:
                press(key, is_code)
                return 0
        for name, keys in custom_commands():
            shortcut = parse_shortcut(keys)
            if query == name.lower() and shortcut:
                press(*shortcut)
                return 0
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv))
