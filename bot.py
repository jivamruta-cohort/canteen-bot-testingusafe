"""Canteen Bot: answers questions from the menu, and never invents a dish."""

from menu import clean_name, find_dish

GREETING = "Hello from the starter."


def greet(_question=""):
    return GREETING


def answer(question, menu):
    dish = find_dish(clean_name(question), menu)
    if dish:
        return f"Yes! {dish} is Rs {menu[dish]['price']}."
    return "Sorry, that is not on our menu."
