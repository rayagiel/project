# IST356 Project: What Should you order at Panera?

This is a datapipeline that scrapes Panera's page on FastFoodNutrition.org, which has the nutritional information for all of the items on the Panera Bread menu. Each item has its own page that is saved into the cache folder. This pipeline scrapes every html file for every item's name, number of calories, grams of fats, grams of proteins, and grams of carbs. The data is compiled into a dataframe and saved into a JSON file. 

The data is then cleaned so it can be manipulated and analyzed. This includes converting the data types and removing empty lines. Once the data is cleaned, the pipeline analyzes each item on the menu and classifies it as "well before", "before", or "right before" based on its protein, carbohydrate and fat content. Each of those categories is ranked as "high", "moderate", or "low". Anything that is classified as "well before" is also labeled as a post workout item. After every menu item is classified, the data is written to the final csv, "panera_menu_classified.csv". 

This dashboard uses this file to return a list of menu items that fit the users workout timeframe. The user picks where their workout is 3-4 hours away, 1-2 hours away, right now, or if they are post-workout. In the dashboard, there are two additional tabs where the user can enter their location and see the top four Panera locations in their city as a pin on a map and the entire Panera Bread menu. 

**Data Source:**
https://fastfoodnutrition.org/#google_vignette
This main page has every single item. The scraper uses this page as a starting point and accesses the individual page with the nutritional information for each item and its various sizes and options. 

## Running Your Code

1. Fork this repository to your own GitHub account.
2. Open your fork in a GitHub Codespace, or clone it and choose Reopen in Container in VS Code (you need Docker Desktop).
3. Copy `.env.example` to a new `.env` file and add your own CENT API key from the CENT IoT Portal.
   Copy this line `CENT_API_KEY="Enter your API key here"` from `.env.example` into your own `.env` replacing the text in quotes with your own CENT API key from the CENT IoT Portal.
4. Once in the repository, open the file code/dashboard.py as a Streamlit app or run `streamlit run code/dashboard.py` in the terminal. This is the only file that needs to be run for the pipeline from the user's perspective. The other modules prepare and analyze the data that is called by the dashboard page. 

- **Python Debugger: Current File** runs the open file as a Python program.
- **Streamlit Run: Current File** runs the open file as a Streamlit app.


From a terminal, run the commands from the repository root:

```bash
streamlit run code/dashboard.py
```

## Folder Layout

| Folder / File | What goes there |
| --- | --- |
| `code/pipeline/scraper.py` | This page follows the ETL format. It extracts the data, transforms each html into a dictionary, and writes each dictionary to a dataframe and stores it as a CSV. |
| `code/pipeline/cleaning.py` | This page takes the data written from load() and removes incorrect rows, converts the data into strings and floats. |
| `code/pipeline/analysis.py` ` | This page takes the cleaned data and analyzes it. Each item is given a rank "high", "moderate", or "low" for proteins, carbohydrates, and fats. It removes non-food items from the dataframe, like drinks, coffees, and salad dressings. It classifies each remaining item as "well before", "before", "right before", or "post workout" based on their fats, carbs, and protein rankings. It writes the data into a CSV file.  |
| `code/pipeline/locator.py` | This page calls the Google Text Search API to locate Panera's in the city the user enters. Every API call is cached, so it is saved as a json. The second half of this page extracts the addresses and coordinates of the top 4 locations from the API response. |
| `code/dashboard.py` | This page  is the final product. It uses the CSV finalized in analysis.py to recommend menu items to the user. It also uses the outputs of locator.py to show users the top 4 Panera locations in their city and uses the coordinates to show each location on the map. The dashboard also shows users the entire Panera menu with nutritional information. |
| `test_unit.py` | This page has a unit test for each function, except for extract() which I tested by verifying the outputs and using transform() and load(). |
| `test_smoke.py` | This page has a smoke test to make sure the pages, cleaning.py, analysis.py, and locator.py run without crashing since there are intermediate steps. The scraper.py page I tested by verifying the outputs written to the cache folder. The dashboard.py file I tested by running it in Streamlit |
| `cache/data` | This folder has all of the data that is saved to the repository. Every Panera menu item has an html file saved in the data folder. |
| `cache/menu` | This holds the 3 versions of the compiled menus, including the original menu from  scraper.py, the cleaned menu from cleaning.py and the classified menu from analysis.py. |
| `cache/geo` | This folder saves each API call from locator.py as a json labeled with the city name. |
| `requirements.txt` | This document has all of the required modules for the project. |


## AI Statement

I used claude.ai and the AI autocomplete in my project. For the autocomplete, I used it when the code it produced was appropriate and correct. At times the code worked based on my existing code and docstring, but at other times it was wrong and I needed to correct it. With Claude, I mainly used Claude to troubleshoot my error messages. When I did not understand what the error message was, I would use Claude to explain the issue in plain English so I could figure out where my code was failing. I also used Claude to help me work through an issue I experienced with scraper.py. The scraper would save a page once a heading appeared, even if the heading was "Just a moment" because it was still loading or an advertisement appeared. Claude helped me find a solution, which was to add an extra line of code that made sure the scraper waited to save the file until the correct heading loaded, and that it did not include "just a moment". 

