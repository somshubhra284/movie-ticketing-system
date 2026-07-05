# Stage 7: Complete Movie Ticket Booking System

# Movie database using dictionaries
movies_db = {
    1: {"name": "The Adventure Begins", "price": 10, "seats": 50},
    2: {"name": "Space Warriors", "price": 12, "seats": 30},
    3: {"name": "Comedy Night", "price": 8, "seats": 60},
    4: {"name": "Pritam and Pedro", "price": 12, "seats": 80}
}

def display_header():
    """Show welcome message"""
    print("\n" + "="*50)
    print("🎬 MOVIE TICKET BOOKING SYSTEM 🎬".center(50))
    print("="*50)

def show_movies():
    """Display all available movies"""
    print("\n🍿 NOW SHOWING:\n")
    for movie_id, details in movies_db.items():
        print(f"{movie_id}. {details['name']}")
        print(f"   Price: ${details['price']} | Seats Available: {details['seats']}")
        print()

def get_movie_choice():
    """Get and validate movie choice"""
    while True:
        try:
            choice = int(input("Select a movie (1-4) or 0 to exit: "))
            if choice == 0:
                return None
            if choice in movies_db:
                return choice
            else:
                print("❌ Invalid choice. Please select 1-4.")
        except ValueError:
            print("❌ Please enter a number.")

def get_ticket_count():
    """Get and validate ticket count"""
    while True:
        try:
            tickets = int(input("How many tickets? "))
            if tickets > 0:
                return tickets
            else:
                print("❌ Please enter a number greater than 0.")
        except ValueError:
            print("❌ Please enter a valid number.")

def book_tickets(movie_id, num_tickets):
    """Process ticket booking"""
    movie = movies_db[movie_id]

    if num_tickets <= movie["seats"]:
        total_cost = num_tickets * movie["price"]
        movie["seats"] -= num_tickets

        print("\n" + "="*50)
        print("✅ BOOKING CONFIRMED! ✅".center(50))
        print("="*50)
        print(f"Movie: {movie['name']}")
        print(f"Tickets: {num_tickets}")
        print(f"Price per ticket: ${movie['price']}")
        print(f"Total Cost: ${total_cost}")
        print(f"Seats Remaining: {movie['seats']}")
        print("="*50)
        return True
    else:
        print(f"\n❌ Sorry! Only {movie['seats']} seats available for {movie['name']}")
        return False

def main():
    """Main program loop"""
    display_header()

    while True:
        show_movies()
        movie_choice = get_movie_choice()

        if movie_choice is None:
            print("\n👋 Thank you for visiting! Goodbye!")
            break

        ticket_count = get_ticket_count()
        book_tickets(movie_choice, ticket_count)

        another = input("\nWould you like to book more tickets? (yes/no): ").lower()
        if another != "yes":
            print("\n👋 Thank you for your booking! Enjoy the movie! 🍿")
            break

# Run the program
if __name__ == "__main__":
    main()
