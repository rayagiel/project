'''
This file will clean all of the data and compile it into one large data set 
This will remove unneccassary items like beverages and salad dressing, 

This file will go through the data and create a classification for each item on the menu
there will be three columns before, pre, and after as a classification for if the item should be
eaten before the workout (3-4 hours), as pre-workout (1-2 hours), or after the workout based 
on protein, fat and carbohydrate amounts 
'''
import pandas as pd
def remove_empty(menu:DataFrame):
    '''
    This function will remove any empty rows from the CSV file and any rows that have an empty value in any column.
    '''
    result = menu.copy()
    result2 = result.dropna()
    return result2

def convert_rows(menu:DataFrame)->Dataframe:
    '''
    This function will convert all of the values in the dataframes from list to strings.
    '''
    menu = menu.copy()
    for row in menu.itterows()->Dataframe:
        row.item = row.item.replace("-"," ")
        row.calories = int(row.calories)
        row.fat = str(row.fat)
        row.fiber = str(row.fiber)
        row.sugars = str(row.sugars)
        row.protein = str(row.protein)
    return menu

def clean_values(amount:str)->int:
    """
    This function will take the value in grams, like this "5g" and 
    convert it from an integer into a string. 
    clean_value("5g") -> 5
    clean_value("10g") -> 10
    """
    return int(amount.split("g")[0])


def remove_irrevelant(menu: DataFrame)->Dataframe:
    """
    This function is to remove menu items that are irrelevant to the pipeline. Since the pipeline is focused on food, 
    this will remove drinks and salad dressing by removing any item that has a value of 0 for 
    calories, fat, fiber, sugars, or protein. 
    has 
    """
    menu = menu.copy()
