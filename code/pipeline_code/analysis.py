""""
This file will take all of the cleaned data and write a functions to create a dataframe 
that will be the responses to the users inputs. It will take their workout timing and return
a list of good options from the panera menu in a dataframe. 

"""
import pandas as pd 
menu = pd.read_csv("cache/menu/panera_menu_cleaned.csv")


def classify_item(item):
    