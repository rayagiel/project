"""Unit tests — each function on small inputs you can check by hand.

Write tests like these for the functions in your project.
"""
import importlib
import sys
from pathlib import Path

import pandas as pd
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
scraper = importlib.import_module("pipeline_code.scraper")
extract = scraper.extract
transform = scraper.transform
load = scraper.load


def test_scraper():
    with sync_playwright() as playwright:
        items = extract(playwright)

    assert items[0] == "asiago-cheese-bagel.html"
    assert items[-1] == "vegetarian-summer-corn-chowder/bread-bowl.html"


def test_transform():
    with sync_playwright() as playwright:
        items = extract(playwright)
        rows = transform(playwright, items)

    assert rows[0] == {'item': "asiago-cheese-bagel", 'calories': ['320'], 'fat': ['5g'], 'fiber': ['2g'], 'sugars': ['4g'], 'protein': ['14g']}
    assert len(rows) == 276


def test_load():
    with sync_playwright() as playwright:
        items = extract(playwright)
        rows = transform(playwright, items)

    load(rows, "panera_menu.csv")
    df = pd.read_csv("cache/menu/panera_menu.csv")
    assert df.loc[0,"item"] == "asiago-cheese-bagel"
    assert df.loc[-1,"item"] == "vegetarian-summer-corn-chowder-bread-bowl"
