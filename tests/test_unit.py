"""Unit tests — each function on small inputs you can check by hand.

Write tests like these for the functions in your project.
"""
[tool.pytest.ini_options]
pythonpath = ["code"]

from playwright.sync_api import sync_playwright 
from scraper import extract, transform, load
import pandas as pd
import pytest
items = extract(playwright) 
rows = transform(playwright, items)

def test_scraper():
    assert extract(Playwright)[0] == "asiago-cheese-bagel.html"
    assert extract(Playwright)[-1] == "vegetarian-summer-corn-chowder/bread-bowl.html"


def test_transform():
    assert transform(Playwright, items)[0] == {'item': "asiago-cheese-bagel", 'calories': ['320'], 'fat': ['5g'], 'fiber': ['2g'], 'sugars': ['4g'], 'protein': ['14g']}
    assert len(transform(Playwright, items)) == 276


def test_load():
    load(rows, "panera_menu.csv")
    df = pd.read_csv("cache/menu/panera_menu.csv")
    assert df.iloc[0] == "asiago-cheese-bagel,['320'],['5g'],['2g'],['4g'],['14g']"
    assert df.iloc[-1]== "vegetarian-summer-corn-chowder-bread-bowl,['880'],['17g'],['6g'],['6g'],['30g']"
