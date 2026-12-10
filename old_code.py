# scraper 

# extract

 # titles = [
#     el.get_attribute("title")
#     for el in page.query_selector_all("li.filter_target")
# ]      
#     for title in titles:
#         url_adder = title.replace(" ", "-").replace("&", "-").replace(",", "-").lower()
#         try:
#             page.wait_for_selector("#nutrition_facts", state="attached", timeout=8000)
#         except Exception:
#             print("  -> no #nutrition_facts. Saved debug files.")
#             with open("data/debug.html", "w") as f:
#                 f.write(page.content())
#             page.screenshot(path=str(("data/debug.png" / "debug.png")), full_page=True)
#             continue
#         page.goto(f"{url}/{url_adder}")
#         page.wait_for_selector("#nutrition_facts")
#         with open(f"data/{title}.html", 'w') as f:
#             f.write(page.content())

# browser = playwright.chromium.launch(headless=True)
# context = browser.new_context()
# page = context.new_page()
# page.goto(https://fastfoodnutrition.org/panera-bread/bacon-egg-cheese-sandwich)

# tables = pd.read_html(page.content())


# transform


# cleaning

# def convert_rows(menu:pd.DataFrame)->pd.DataFrame:
#     '''
#     This function will convert all of the values in the dataframes from list to strings.
#     '''
#     menu = menu.copy()
#     menu["item"] = menu["item"].str.replace("-", " ", regex=False)
#     menu["fat"] = str(menu["fat"][0])
#     menu["fiber"] =str(menu["fiber"][0])
#     menu["sugars"] =str(menu["sugars"][0])
#     menu["protein"] =str(menu["protein"][0])
#     return menu