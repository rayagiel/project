"""Unit tests — each function on small inputs you can check by hand.

Write tests like these for the functions in your project.
"""
import importlib
import sys
from pathlib import Path

import pandas as pd
from playwright.sync_api import sync_playwright
from pipeline_code.cleaning import clean_values

from pipeline_code.scraper import extract, transform, load
from pipeline_code.cleaning import remove_empty, clean_values, clean_df
items = ["cache/data/apple.html", "cache/data/everything-bagel.html", "cache/data/espresso.html"]

def test_scraper():
    with sync_playwright() as playwright:
        items = extract(playwright)

    assert items[0] == "asiago-cheese-bagel.html"
    assert items[-1] == "vegetarian-summer-corn-chowder/bread-bowl.html"


def test_transform():
    with sync_playwright() as playwright:
        items = ["cache/data/apple.html", "cache/data/everything-bagel.html", "cache/data/espresso.html"]
        rows = transform(playwright, items)

    assert rows[0] == {'item': "apple", 'calories': ['80'], 'fat': ['0g'], 'fiber': ['4g'], 'sugars': ['15g'], 'protein': ['0g']}
    assert len(rows) == 3


def test_load():
    with sync_playwright() as playwright:
        items = ["cache/data/apple.html", "cache/data/everything-bagel.html", "cache/data/espresso.html"]
        rows = transform(playwright, items)

    load(rows, "panera_menu.csv")
    df = pd.read_csv("cache/menu/panera_menu.csv")
    assert df.loc[0,"item"] == "apple"
    assert df.loc[2,"item"] == "espresso"

def test_remove_empty():
    df = pd.DataFrame({"item": ["apple", None], "calories": ["80", None]})
    df2 = remove_empty(df)
    assert len(df2) == 1
    assert df2.loc[0,"item"] == "apple"

def test_clean_values():
    assert clean_values("5g") == 5
    assert clean_values("10g") == 10

def test_clean_df():
    df = pd.DataFrame({"calories": ["80"], "fat": ["0g"], "fiber": ["4g"], "sugars": ["15g"], "protein": ["0g"]})
    df2 = clean_df(df)
    assert df2.loc[0,"calories"] == 80
    assert df2.loc[0,"fat"] == 0
