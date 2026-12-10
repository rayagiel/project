'''
This file will clean all of the data and compile it into one large data set 
This will remove unneccassary items like beverages and salad dressing, 

This file will go through the data and create a classification for each item on the menu
there will be three columns before, pre, and after as a classification for if the item should be
eaten before the workout (3-4 hours), as pre-workout (1-2 hours), or after the workout based 
on protein, fat and carbohydrate amounts 
'''
import pandas as pd

data_path = "cache/menu/panera_menu.csv"
menu = pd.read_csv(data_path)
def remove_empty(menu:pd.DataFrame):
    '''
    This function will remove any empty rows from the CSV file and any rows that have an empty value in any column.
    '''
    result = menu.copy()
    result2 = result.dropna()
    return result2

def clean_values(amount:str)->int:
    """
    This function will take the value in grams, like this "5g" and 
    convert it from an integer into a string. 
    clean_value("5g") -> 5
    clean_value("10g") -> 10
    """
    value = amount.replace("[", "").replace(']', '').replace("g","").replace("'", '')
    if value == "":
        value = "0"
    else:
        value = float(value)
    return value

def clean_df (menu:pd.DataFrame)->pd.DataFrame:
    """
    This function will clean the dataframe by removing any empty rows and converting 
    all of the values in the dataframe from list to strings.
    It will also clean the values in the dataframe by removing the 
        "g" from the end of the values in the fat, fiber, sugars, and protein columns.
    """
    menu = remove_empty(menu)
    menu["calories"] = menu["calories"].apply(lambda row: clean_values(row))
    menu["fat"] = menu["fat"].apply(lambda row: clean_values(row))
    menu["fiber"] = menu["fiber"].apply(lambda row: clean_values(row))
    menu["sugars"] = menu["sugars"].apply(lambda row: clean_values(row))
    menu["protein"] = menu["protein"].apply(lambda row: clean_values(row))
    menu.to_csv("cache/menu/panera_menu_cleaned.csv", index=False)
    print(f"Data loaded to cache/menu/panera_menu_cleaned.csv")
    return menu


if __name__ == "__main__":
    
   menu = clean_df(menu)
   print(menu.sample(5))
