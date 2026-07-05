# Stage 5: Using loops

movies = ["The Adventure Begins", "Space Warriors", "Comedy Night", "Pritam and Pedro"]
prices = [10, 12, 8, 12]
available_seats = [50, 30, 60, 80]

print("🎬 Welcome to the Movie Theater!")
print("\n🍿 Now Showing:")

# Use a loop to display all movies
for i in range(len(movies)):
    print(str(i + 1) + ".", movies[i], "- $" + str(prices[i]), "(" + str(available_seats[i]), "seats)")

choice = input("\nChoose a movie (1-4): ")
choice = int(choice) - 1

tickets_wanted = input("How many tickets? ")
tickets_wanted = int(tickets_wanted)

# Check availability
if tickets_wanted <= available_seats[choice]:
    total_cost = tickets_wanted * prices[choice]
    print("✅ Booking confirmed!")
    print("Movie:", movies[choice])
    print("Tickets:", tickets_wanted)
    print("Total: $" + str(total_cost))
else:
    print("❌ Sorry, only", available_seats[choice], "seats available")
