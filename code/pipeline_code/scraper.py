"""
This file will scrape this website https://fastfoodnutrition.org/panera-bread#google_vignette


It will compile all of the nutritional data for all of the panera bread menus by each section of the menu. 

It will cache the file so it does not need to be called constantly and protects against the 
website changing

This will follow the extract, transform, and load framework

This will also compile a list of all panera bread locations across the united states
 
"""


from playwright.sync_api import Playwright, sync_playwright, expect
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
import pandas as pd
import os
url = "https://fastfoodnutrition.org/panera-bread/"

# this sizes list has all of the options of the standard items on the menu. The scraper will go through each of 
# these options and extract the nutritional data for each variation.
sizes = ["half", "full", "cup", 'bowl', 'bread-bowl', "whole",
              'medium', 'large', 'regular', 'small', '20-oz', '12-oz', ]
souffle = ['four-cheese', 'spinach-artichoke', 'spinach-bacon','ham-swiss']
focaccia = ["black-pepper","asiago-cheese", 'sea-salt']
brittany = ['cherry-cheese', 'cheese-brittany', 'chocolate']
oatmeal =['strawberries-pecans', 'almonds-quinoa-honey', 'berries-granola'] 


def extract(playwright: Playwright) -> list[str]:
    """
    This function with go through the website and extract all of the nutritional data for each menu item and save it to a csv file. 

    It will extract the category (header), the item names, and the number of calories, fat, fiber, sugars, and protein for each item.

    It will be returned to a csv file. 
    """
    os.makedirs("cache/data", exist_ok=True)
    browser = playwright.chromium.launch(headless=True)
    context = browser.new_context()
    page = context.new_page()
    page.goto(url)
    page.wait_for_function("() => !document.title.toLowerCase().includes('just a moment')", timeout=45000)
    page.wait_for_selector("li.filter_target a", timeout=15000)
    
    #for heading in headings:
    items = []
    result = []
    headings = page.query_selector_all("h2")
    for heading in headings:
        category = heading.inner_text().replace(" ", "_").replace("&", "").replace(",", "").lower()
        box = heading.query_selector("xpath=following-sibling::div[1]")
        if box is None:
            continue
        for a in box.query_selector_all("li.filter_target a"):
            items.append((category, a.get_attribute("href")))
    print(f"Found {len(items)} items")  

    for category, href in items:
        name = href.rstrip("/").split("/")[-1]
        path = f"cache/data/{name}.html"
        if os.path.exists(path):
            result.append(path)
            continue

        try:
            page.goto(f"https://fastfoodnutrition.org{href}")
            page.wait_for_function("() => !document.title.toLowerCase().includes('just a moment')", timeout=45000)
            page.wait_for_selector("h1", timeout=15000)
        except Exception:
            continue
        options = page.query_selector("#contentarea > div:nth-child(3) > div.row > div:nth-child(2) > div:nth-child(1)")
        if options is not None:
            if "oatmeal" in page.query_selector("h1").inner_text().lower():
                variations = oatmeal
            elif "souffle" in page.query_selector("h1").inner_text().lower():
                variations = souffle
            elif "focaccia" in page.query_selector("h1").inner_text().lower():
                variations = focaccia
            elif "brittany" in page.query_selector("h1").inner_text().lower():
                variations = brittany
            else:
                variations = sizes
        
            for size in variations:
                size_path = f"cache/data/{name}-{size}.html"
                if os.path.exists(size_path):
                    result.append(size_path)
                    continue
                try:
                    response = page.goto(f"https://fastfoodnutrition.org{href}/{size}")
                except PlaywrightTimeoutError:
                    continue
                if response is None:
                    continue
                if response.status in (403, 503):
                    try:
                        page.wait_for_function("() => !document.title.toLowerCase().includes('just a moment')", timeout=30000)
                        page.wait_for_selector("h1", timeout=10000)
                    except Exception:
                        continue
                elif response.status != 200:
                    continue
                if page.url != f"https://fastfoodnutrition.org{href}/{size}":
                    continue
                if "just a moment" in page.title().lower():
                    continue
                result.append(size_path)
                with open(size_path, "w", encoding="utf-8") as f:
                    f.write(page.content())
        else:
            with open(path, "w", encoding="utf-8") as f:
                f.write(page.content())
            result.append(path)

    browser.close()
    print("Menu data extracted and saved to data folder.")
    return result


def transform(playwright: Playwright, menu_file: list[str]) -> list[dict]:
    """
    This function will transform the extracted data from 207 html files into list of dictionaries with a dictionary for each item on the menu.
    """
    browser = playwright.chromium.launch(headless=True)
    context = browser.new_context(java_script_enabled=False)
    page = context.new_page()
    result = []
    for path in menu_file:
        with open(path, "r") as f:
            html = f.read()
        page.set_content(html, wait_until="domcontentloaded")
        
        # parse the HTML and extract the menu information       
        item = path.split("/")[-1].replace(".html", "")
        calories = page.get_by_title("Calories in a").first.all_inner_texts()
        fat = page.get_by_title("Amount of fat ").first.all_inner_texts()
        carbs = page.get_by_title("Amount of carbohydrates ").first.all_inner_texts()
        protein = page.get_by_title("Amount of protein ").first.all_inner_texts()

        # store in a dictionary
        row = {
            "item": item,
            "calories": calories,
            "fat": fat,
            "carbs": carbs,
            "protein": protein
        }
        # add the dictionary to the result list
        result.append(row)
    browser.close()
    return result

def load(data:list[dict], filename:str="panera_menu.csv"):
    """
    This function will load the transformed data into a csv file. This will save the data to a csv file in the data folder. 
    If the file already exists, it will be overwritten.
    """
    os.makedirs("cache/menu", exist_ok=True)  # creates data/ if missing
    path = os.path.join("cache/menu", filename)
    df = pd.DataFrame(data)
    df.to_csv(path, index=False)
    print(f"Data loaded to {path}")



if __name__ == "__main__":
    
    with sync_playwright() as playwright:
        #items = ["cache/data/apple.html", "cache/data/everything-bagel.html", "cache/data/espresso.html"]
        items = extract(playwright)
        rows = transform(playwright, items)
        #load(rows, "smoke_test.csv")
        load(rows, "panera_menu.csv")
        print(rows[1])
        # i used the two lines to make sure transform and load worked without having to run extract each time