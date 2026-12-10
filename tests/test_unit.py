"""Unit tests — each function on small inputs you can check by hand.

Write tests like these for the functions in your project.
"""

import pandas as pd
from playwright.sync_api import sync_playwright
from pipeline_code.cleaning import clean_values

from pipeline_code.scraper import extract, transform, load
from pipeline_code.cleaning import remove_empty, clean_values, clean_df
from pipeline_code.analysis import rank_protein, rank_carbs, rank_fats, classify_items, identify_post_meals, remove_non_food, add_classification, filter_menu
from pipeline_code.locator import api_call, extract_locations

items = ["cache/data/apple.html", "cache/data/everything-bagel.html", "cache/data/espresso.html"]

def test_scraper():
    with sync_playwright() as playwright:
        items = extract(playwright)

    assert items[0] == "cache/data/asiago-cheese-bagel.html"
    assert items[-1] == "cache/data/vegetarian-summer-corn-chowder.html"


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


def test_rank_protein():
    assert rank_protein(30) == "high"
    assert rank_protein(15) == "moderate"
    assert rank_protein(5) == "low"

def test_rank_carbs():
    assert rank_carbs(70) == "high"
    assert rank_carbs(40) == "moderate"

def test_rank_fats():
    assert rank_fats(25) == "high"
    assert rank_fats(5) == "low"
    assert rank_fats(15) == "moderate"

def test_classify_items():
    assert classify_items("high", "high", "moderate") == "well before"
    assert classify_items("low", "low", "low") == "right before"
    assert classify_items("moderate", "moderate", "low") == "before"
    assert classify_items("low", "moderate", "low") == "other"
    assert classify_items("high", "low", "low") == "other"

def test_identify_post_meals():
    assert identify_post_meals("well before") == True
    assert identify_post_meals("before") == False
    assert identify_post_meals("other") == False

def test_remove_non_food():
    df = pd.DataFrame({"item": ["latte", "apple"], "calories": [100, 80]})
    df2 = remove_non_food(df)
    assert len(df2) == 1


def test_add_classification():
    menu = pd.read_csv("cache/menu/panera_menu_cleaned.csv")
    result = add_classification(menu)
    assert "when" in result.columns
    assert "post_workout" in result.columns
    assert len(result.columns) == 10

def test_filter_menu():
    menu = pd.DataFrame({"post_workout": [True, False]})
    menu2 = pd.DataFrame({"when": ["well before", "well before", "before", "right before"]})
    filtered = filter_menu(menu, "post workout")
    filtered2 = filter_menu(menu2, "well before")
    assert len(filtered) == 1
    assert len(filtered2) == 2
    

def test_call_api():
    syracuse = api_call("syracuse")
    assert syracuse["status"] == "OK"
    assert "results" in syracuse
    assert len(syracuse["results"]) > 0
    assert "location" in syracuse["results"][0]["geometry"]

def test_extract_locations():
    syracuse_locations = extract_locations(api_call("syracuse"))
    assert len(syracuse_locations) > 0
    assert len(syracuse_locations) == 4 
    assert syracuse_locations[0]['lat'] == 43.0465956
