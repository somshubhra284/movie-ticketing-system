# Stage 3: Conditional logic

movie_name = "The Adventure Begins"
ticket_price = 10
available_seats = 50

print("🎬 Welcome to the Movie Theater!")
print("Now Showing:", movie_name)
print("Ticket Price: $" + str(ticket_price))
print("Available Seats:", available_seats)
print()

tickets_wanted = input("How many tickets do you want? ")
tickets_wanted = int(tickets_wanted)

# Check if we have enough seats
if tickets_wanted <= available_seats:
    total_cost = tickets_wanted * ticket_price
    print("✅ Great! Your total is $" + str(total_cost))
else:
    print("❌ Sorry, we only have", available_seats, "seats available")
