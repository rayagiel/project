""""
This file will take all of the cleaned data and write a functions to create a dataframe 
that will be the responses to the users inputs. It will take their workout timing and return
a list of good options from the panera menu in a dataframe. 

"""
import pandas as pd 
menu = pd.read_csv("cache/menu/panera_menu_cleaned.csv")


def rank_protein(protein:float):
    """
    This will rank protein levels as high, moderate, or low. 
    """
    if protein > 25:
        return "high"
    elif protein >= 10:
        return "moderate"
    return "low"

def rank_carbs(carbs:float):
    """
    Rank carbs as high, moderate, or low.
    """
    if carbs > 60:
        return "high"
    elif carbs >= 30:
        return "moderate"
    return "low"

def rank_fats(fats:float):
    """
        This will rank fat levels as high, moderate, or low. 
        """
    if fats > 20:
        return "high"
    elif fats >= 10:
        return "moderate"
    return "low"

def classify_items(protein: str, carbs: str, fats:str)->str:
    """
    This will classify an item as well before, before, right before, or other based on its
    protein, carb, and fat ranks
    """
    if protein == "high" and carbs =="high" and fats =="moderate":
        return "well before"
    elif protein == "moderate" and carbs =="moderate" and fats == "low":
        return "before"
    elif protein =="low" and carbs == "low" and fats =="low":
        return "right before"
    else:
        return "other"

def identify_post_meals(when:str)->bool:
    """
    Since 3-4 before workout meals are recommended to be similar to post workout meals, any well before menu item 
    will also be flagged as a post workout menu option. 
    """
    if when == "well before":
        return True
    else:
        return False
    
def remove_non_food(menu: pd.DataFrame):
    """
    This function removes all rows that have zero calories. It is going to remove salad dressings and drinks that were triggering
    the immediately before a workout rule because of the low fat, protein, and carb content. It will also remove items with labels
    late latte, iced or lemonde because they are not relevant, but have too many calories. 
    """
    non_food =["latte", "iced", "lemonade", "dressing", "cappuccino", "vinaigrette",'mocha', 'coffee']
    menu = menu.copy()
    menu = menu[menu["calories"]>20]
    menu = menu[~menu["item"].str.contains("|".join(non_food))]
    menu = menu
    return menu

def add_classification(menu:pd.DataFrame):
    """
    This function ranks the protein, carbs, and fats using the earlier functions but applied across the entire dataframe.
    It will also add the "when" column based on the classify_items() function and the identify_post_meals() using that function. It will also 
    remove zero calorie items. 
    This is the final menu version that will be used by the dashboard.
    """
    menu = remove_non_food(menu)
    menu["protein_rank"] = menu["protein"].apply(lambda row:rank_protein(row))
    menu["carbs_rank"] = menu["carbs"].apply(lambda row:rank_carbs(row))
    menu["fats_rank"] = menu["fat"].apply(lambda row:rank_fats(row))
    menu["when"] = menu.apply(lambda row:classify_items(row["protein_rank"], row["carbs_rank"], row["fats_rank"]), axis=1)
    menu["post_workout"] = menu.apply(lambda row: identify_post_meals(row["when"]), axis=1)
    
    print("Menu classified!")
    menu.to_csv("cache/menu/panera_menu_classified.csv", index=False)
    return menu
    

def filter_menu(menu: pd.DataFrame, when: str):
    """
    Filter menu by when the meal is to be eaten. This function will be called in the dashboard and return the best options for the user 
    based on when they are going to workout. 
    """
    if when == "post workout":
        result = menu[menu["post_workout"]==True]
    else:
        result = menu[menu["when"]==when]
    return result


if __name__ == "__main__":
    
   menu = add_classification(menu)
   filtered = filter_menu(menu, "post workout")
   print(filtered.sample(5))
