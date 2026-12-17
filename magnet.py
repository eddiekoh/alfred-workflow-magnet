#!/usr/bin/env python3
"""Magnet window positions via Alfred: `mag top left`, `mag max`, ..."""
import json, subprocess, sys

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

def press(key, is_code):
    what = "key code %d" % key if is_code else 'keystroke "%s"' % key
    script = 'tell application "System Events" to %s using {control down, option down}' % what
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
        print(json.dumps({"items": items or [{"title": "No matching position", "valid": False}]}))
    elif cmd == "go":
        for name, aliases, key, is_code in POSITIONS:
            if query == name.lower() or query in aliases:
                press(key, is_code)
                return 0
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv))
