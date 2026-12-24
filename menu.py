"""The canteen's menu."""

import json
import os


def clean_name(name):
    return name


def load_menu(path):
    with open(path, encoding="utf-8") as f:
        items = json.load(f)
    items += load_profile().get("dishes", [])
    return {clean_name(item["name"]): item for item in items}


def load_profile():
    """The canteen's specials, kept in mybot.json. The portal fills it when you start."""
    if not os.path.exists("mybot.json"):
        return {}
    with open("mybot.json", encoding="utf-8") as f:
        return json.load(f)


def find_dish(words, menu):
    for name in menu:
        if name in words:
            return name
    return None
