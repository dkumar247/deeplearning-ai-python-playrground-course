# print("""hello
# multiline comment is
# here""")

# print((543-32)*5/9) #in celsius

# exponent in python
# print(4**2*2)

# formatted string
# print(f"Hello I am Deepanshu, {29} years old")
# print(f"Rectangle with 2 and 4 side cm has area of{4*2} cm squared")
# print(f"""This is a multiline f string
# is it looking {2**5*3.55353:0.0f} times
# good?""")

# variables in python
# countries_visited = 3
# countries_to_visit = 11
#
# print(f"""I have visited {countries_visited} countries. I plan to visit {countries_to_visit} more countries,
#       and when I'm done I will have visited {countries_visited + countries_to_visit} countries.""")

# from helper_functions import print_llm_response
# fav_game = "sudoku"
# fav_movie = "the working man"
# fav_food = "white sauce pasta"
# print_llm_response(f"""
# Write me a song based on {fav_game}, {fav_movie} and {fav_food}
# """)

# print(type(17))
#
# str_len = len("Hello world!")
# print(str_len)

# more complicated example
# name = "Tommy"
# potatoes = 4.75
# prompt = f"""Write a couplet about my friend {name} who has about {round(potatoes)} potatoes"""
# response = get_llm_response(prompt)
# print(response)

# lists in python
# friends_list = ["deepanshu", "tommy", "richard"]
# print(len(friends_list))
# print(type(friends_list))
# first_friend = friends_list[0]
# print(first_friend)
# friends_list.append("Otto")
# print(friends_list)
# friends_list.remove("tommy")
# print(friends_list)

# organize data using dictionary
# ice_cream_flavors = {
#   "Mint Chocolate Chip": "Refreshing mint ice cream studded with decadent chocolate chips.",
#   "Cookie Dough": "Vanilla ice cream loaded with chunks of chocolate chip cookie dough.",
#   "Salted Caramel": "Sweet and salty with a smooth caramel swirl and a hint of sea salt."
# }
# print(ice_cream_flavors.keys())
# print(ice_cream_flavors.values())
# print(ice_cream_flavors["Mint Chocolate Chip"])
# # print(ice_cream_flavors["Rock"]) #gives error
# ice_cream_flavors["hello"] = "world"
# print(ice_cream_flavors)
# ice_cream_flavors[4] = "hello"
# print(ice_cream_flavors)
# ice_cream_flavors["cat list"] = ["yo", "yo1", "yo2"]
# print(ice_cream_flavors)
# ice_cream_flavors["boolean_value_example"] = True
# print(ice_cream_flavors)
#
# tommy_my_friend = True
# deepan_my_friend = False
# print(tommy_my_friend and deepan_my_friend)
# print(tommy_my_friend or deepan_my_friend)


# task_list = [
#   {
#     "description": "Compose a brief email to my boss explaining that I will be late for next week's meeting.",
#     "time_to_complete": 3
#   },
#   {
#     "description": "Create an outline for a presentation on the benefits of remote work.",
#     "time_to_complete": 60
#   },
#   {
#     "description": "Write a 300-word review of the movie 'The Arrival'.",
#     "time_to_complete": 30
#   },
#   {
#     "description": "Create a shopping list for tofu and olive stir fry.",
#     "time_to_complete": 5
#   }
# ]

# task = task_list[0]
# print(task)
# if task["time_to_complete"] <= 5 :
#   task_to_do = task["description"]
#   print_llm_response(task_to_do)

# Reading from text files - classification
# from helper_functions import get_llm_response, print_llm_response
# files = ["cape_town.txt", "madrid.txt", "rio_de_janeiro.txt", "sydney.txt", "tokyo.txt"]
# for file in files:
#   # Read journal file for the city
#   f = open(file, "r")
#   journal = f.read()
#   f.close()
#
#   # Create prompt
#   prompt = f"""Respond with "Relevant" or "Not relevant":
#     the journal describes restaurants and their specialties.
#
#     Journal:
#     {journal}"""
#
#   # Use LLM to determine if the journal entry is useful
#   print(f"{file} -> {get_llm_response(prompt)}")
# I am using AI to determine whether different texts are "relevant" or "not relevant" using an LLM. Does this task have a specific name in AI?
# text classification


# Note that you use `'w'` instead of `'r'` and `f.write` instead of `f.read` here, in contrast to when you read in a file.

# CSV processing
# Imports
# from helper_functions import get_llm_response, print_llm_response, display_table
# from IPython.display import Markdown
# import csv
# f = open("itinerary.csv", 'r')
# csv_reader = csv.DictReader(f)
# itinerary = []
# for row in csv_reader:
#   print(row)
#   itinerary.append(row)
# f.close()
# print(itinenary)
# type(itinerary)
# Print item 0
# print(itinerary[0])
# print(itinerary[0]["Country"])
# prints in table format
# display_table(itinerary)
# Create an empty list to store the filtered data
# filtered_data = []

# Filter by country
# for trip_stop in itinerary:
#   # For example: get the destinations located in "Japan"
#   if trip_stop["Country"] == "Japan":
#     filtered_data.append(trip_stop)
# display_table(filtered_data)

# def print_journal(name):
#   f = open(name, "r")
#   journal = f.read();
#   f.close();
#   print(journal)
#
# print_journal("test.txt")


from IPython.display import Markdown
# import csv
# def read_csv(file):
#   f = open(file, "r")
#
#   csv_reader = csv.DictReader(f)
#   data = []
#   for row in csv_reader:
#     data.append(row)
#   f.close()
#
#   return data
#
# # Read the itinerary.csv file
# itinerary = read_csv("itinerary.csv")
#
# # Display the itinerary
# display_table(itinerary)


# Importing techniques
# from helper_functions import get_llm_response
# import helper_functions - this imports all functions
# then make a call
# helper_functions.print_llm_response("What is the capital of France?")
# from file import function



# import pandas as pd
# # Dataset adapted from here https://www.kaggle.com/datasets/nehalbirla/vehicle-dataset-from-cardekho
# data = pd.read_csv('car_data.csv')
# print(data)
# # Code to show only the cars with a price >= 10000
# print(data[data["Price"]>=10000])
# # Show all the cars from the 2015
# print(data[data["Year"]==2015])
# filtered_data = data[data["Year"]==2015]
# print(filtered_data["Price"].median())
# # Note the .pyplot
# import matplotlib.pyplot as plt
# plt.scatter(data["Kilometer"], data["Price"])
# plt.title('Car Price vs. Kilometers Driven')
# plt.xlabel('Kilometers Driven')
# plt.ylabel('Price (in USD)')
# plt.show()
# OR
# plt.scatter(data["Kilometer"], data["Price"], color='red')
# plt.title('Car Price vs. Kilometers Driven', fontsize=16)
# plt.xlabel('Kilometers Driven')
# plt.ylabel('Price (in USD)')
# # Add the grid
# plt.grid(True)
# # Display the plot
# plt.show()




!pip install bs4
from bs4 import BeautifulSoup
import requests # let's you download webpages into python
from helper_functions import *
from IPython.display import HTML, display
# The url from one of the Batch's newsletter
url = 'https://www.deeplearning.ai/the-batch/the-world-needs-more-intelligence/'
# Getting the content from the webpage's contents
response = requests.get(url)
# Print the response from the requests
print(response)
HTML(f'<iframe src={url} width="60%" height="400"></iframe>')
# Using beautifulsoup to extract the text
soup = BeautifulSoup(response.text, 'html.parser')
# Find all the text in paragraph elements on the webpage
all_text = soup.find_all('p')
# Create an empty string to store the extracted text
combined_text = ""
# Iterate over 'all_text' and add to the combined_text string
for text in all_text:
  combined_text = combined_text + "\n" + text.get_text()
# Print the final combined text
print(combined_text)
prompt = f"""Extract the key bullet points from the following text.
Text:
{combined_text}
"""
print_llm_response(prompt)


!pip install aisetup
from aisetup import get_llm_response
response = get_llm_response("Why is the programming language called Python?")
# Print LLMs response
print(response)