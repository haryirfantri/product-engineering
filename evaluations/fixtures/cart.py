"""Deliberately broken. The evaluator copies only this file into the checkout."""
PRICE = 1200


def reload_cart(items, saved):
    items.extend(saved)


def total(items):
    return len(items) * PRICE
