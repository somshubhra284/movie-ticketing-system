# Stage 6: Using functions

movies = ["The Adventure Begins", "Space Warriors", "Comedy Night", "Pritam and Pedro"]
prices = [10, 12, 8, 12]
available_seats = [50, 30, 60, 80]

def show_movies():
    """Display all available movies"""
    print("🎬 Welcome to the Movie Theater!")
    print("\n🍿 Now Showing:")
    for i in range(len(movies)):
        print(str(i + 1) + ".", movies[i], "- $" + str(prices[i]), "(" + str(available_seats[i]), "seats)")

def book_tickets(movie_index, num_tickets):
    """Process a ticket booking"""
    if num_tickets <= available_seats[movie_index]:
        total_cost = num_tickets * prices[movie_index]
        available_seats[movie_index] -= num_tickets  # Update available seats
        print("\n✅ Booking confirmed!")
        print("Movie:", movies[movie_index])
        print("Tickets:", num_tickets)
        print("Total: $" + str(total_cost))
        print("Remaining seats:", available_seats[movie_index])
        return True
    else:
        print("\n❌ Sorry, only", available_seats[movie_index], "seats available")
        return False

# Main program
show_movies()

choice = input("\nChoose a movie (1-4): ")
choice = int(choice) - 1

tickets_wanted = input("How many tickets? ")
tickets_wanted = int(tickets_wanted)

book_tickets(choice, tickets_wanted)
