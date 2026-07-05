# Stage 4: Using lists

movies = ["The Adventure Begins", "Space Warriors", "Comedy Night", "Pritam and Pedro"]
prices = [10, 12, 8, 12]
available_seats = [50, 30, 60, 80]

print("🎬 Welcome to the Movie Theater!")
print("\n🍿 Now Showing:")
print("1.", movies[0], "- $" + str(prices[0]))
print("2.", movies[1], "- $" + str(prices[1]))
print("3.", movies[2], "- $" + str(prices[2]))
print("4.", movies[3], "- $" + str(prices[3]))

choice = input("\nChoose a movie (1-4): ")
choice = int(choice) - 1  # Convert to list index (0, 1, or 2)

print("\nYou selected:", movies[choice])
print("Price:", prices[choice])
print("Available Seats:", available_seats[choice])
