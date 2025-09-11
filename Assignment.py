# favourite movies

# Step 1: Create a list of favorite movies
movies = ["Blindspot", "Blood shot", "witch hunter", "see", "The Avengers"]

print("Your favorite movies are:")
print(movies)

# Step 2: Let the user add a new movie
new_movie = input("Enter a movie to add: ")
movies.append(new_movie)

# Step 3: Let the user remove a movie
remove_movie = input("Enter a movie to remove: ")
if remove_movie in movies:
    movies.remove(remove_movie)
else:
    print(f"'{remove_movie}' was not found in the list.")

# Step 4: Print the final sorted list
movies.sort()
print("\nFinal sorted movie list:")
print(movies)
