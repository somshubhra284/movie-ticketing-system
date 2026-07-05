# Stage 2: Getting user input

movie_name = "The Adventure Begins"
ticket_price = 10
available_seats = 50

print("🎬 Welcome to the Movie Theater!")
print("Now Showing:", movie_name)
print("Ticket Price: $" + str(ticket_price))
print("Available Seats:", available_seats)
print()

# Get user input
tickets_wanted = input("How many tickets do you want? ")
tickets_wanted = int(tickets_wanted)  # Convert text to number

print("You want to book", tickets_wanted, "tickets")
