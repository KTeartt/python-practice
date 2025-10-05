# List: Hold ordered data. List items are assigned by place values starting from 0. Called by [0], [1], [2], etc.
# List exercise: Movies

movies = ["Friday", "The Color Purple", "Hunger Games"]
print(movies[1]) # prints 2nd item from list
movies.append("Titanic") # adds item to list
print(movies)
movies.remove("Hunger Games") # removes item from list

# Dictionary: Contain "name": "value" pairs — like labeled data.
# Dictionary exercise

career = {"name": "Keshon", "school": "Wilmington University", "goal": "AI/ML Optimization Engineer"}
print(career["goal"]) # prints value of specific key in indicated dictionary (AI/ML Optimization Engineer)
career["skills"] = "Python for Data Analysis, SQL queries, Data visualization with Matplotlib/Pandas" # adds key("skills")-value("Python for Data Analysis, SQL queries, Data visualization with Matplotlib/Pandas") pair to dictionary
print(career)

# Set: Hold unordered data and have no duplicates.
# Set exercise

city = {"Rio de Janeiro", "Cancun", "Tokyo", "Dubai", "Paris"}
print(city) # prints set items without specific order
city.add("Agra") # adds item randomly within set
print(city)
city.add("Rio de Janeiro") # attempt to add duplicate
print(city) # duplicate unsuccessful in a set