'''
This file will clean all of the data and compile it into one large data set 
This will remove unneccassary items like beverages and salad dressing, 

This file will go through the data and create a classification for each item on the menu
there will be three columns before, pre, and after as a classification for if the item should be
eaten before the workout (3-4 hours), as pre-workout (1-2 hours), or after the workout based 
on protein, fat and carbohydrate amounts 
'''
import pandas as pd
def remove_empty(menu:dataframe):
    '''
    This function will remove any empty rows from the CSV file and any rows that have an empty value in any column.
    '''
    result = menu.copy()
    result2 = result.dropna()
    return result2

def convert_rows(menu:dataframe):
    '''
    This function will convert all of the values in the dataframes from list to strings.
    '''
    menu = menu.copy()