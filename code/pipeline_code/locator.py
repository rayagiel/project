"""
This file will take a city and turn it into a list of nearby panera bread locations.
This will be done using an API call with a city and a data set using a google/places/textsearc
 API method 
  - this will give me the address and the longitude and latitude
where the input will be the city and the dataframe of all panera bread locations and the
respone will be AI's response (4 closest locations)

this response includes the address which will be used to create a list and the coordinates which will
be added to a map
the responses will be cached so only one api call per city is required


Those four locations will be converted to lon and lats and shown on a folium map for the user
this is going to be written as a function and called on the respose of the first function in the 
dashboard


"""