#Write a Python program to create a .csv file to store the following table: Movie Name, Year, Country, Genre, Director, Lead Actor, Revenue, Average Rating.


import csv

# Define the data
movie_data = [('The Shawshank Redemption', 1994, 'USA', 'Drama', 'Frank Darabont', 'Tim Robbins', 58.5, 9.3),
              ('The Godfather', 1972, 'USA', 'Crime', 'Francis Ford Coppola', 'Marlon Brando', 245.1, 9.2),
              ('The Dark Knight', 2008, 'USA', 'Action', 'Christopher Nolan', 'Christian Bale', 1005.0, 9.0),
              ('Forrest Gump', 1994, 'USA', 'Drama', 'Robert Zemeckis', 'Tom Hanks', 677.9, 8.8),
              ('Inception', 2010, 'USA', 'Sci-Fi', 'Christopher Nolan', 'Leonardo DiCaprio', 829.9, 8.8)]

# Write the data to a .csv file
with open('movies.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['Movie Name', 'Year', 'Country', 'Genre', 'Director', 'Lead Actor', 'Revenue', 'Average Rating'])
    writer.writerows(movie_data)
    print("CSV create Successfully")