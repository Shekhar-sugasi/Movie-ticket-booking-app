class Movie:
    def __init__(self, name, seats):
        self.name = name
        self.seats = seats


class BookingSystem:
    def __init__(self, movies):
        self.movies = movies
        self.bookings = []

    def show_movies(self):
        print("\n---- Available Movies ----")
        for i, movie in enumerate(self.movies, 1):
            print(f"{i}. {movie.name} (Seats left: {movie.seats})")
        print("4. View Bookings")
        print("5. Exit")

    def book_ticket(self, choice):
        movie = self.movies[choice - 1]

        if movie.seats <= 0:
            print(f"Sorry! No seats left for {movie.name}.")
            return

        name = input("Enter your name for booking: ").strip()
        movie.seats -= 1

        self.bookings.append((name, movie.name))
        print(f"Ticket booked successfully for {name} to watch '{movie.name}'.")

    def view_bookings(self):
        if not self.bookings:
            print("\nNo bookings yet.")
            return

        print("\n---- Your Bookings ----")
        for i, (user, movie_name) in enumerate(self.bookings, 1):
            print(f"{i}. {user} - {movie_name}")

    def run(self):
        while True:
            self.show_movies()
            choice = input("Choose an option: ").strip()

            if choice in ["1", "2", "3"]:
                self.book_ticket(int(choice))
            elif choice == "4":
                self.view_bookings()
            elif choice == "5":
                print("Thank you for using Movie Ticket Booking System!")
                break
            else:
                print("Invalid option. Try again.")


def main():
    movies = [
        Movie("Avengers: Endgame", 5),
        Movie("Inception", 3),
        Movie("Interstellar", 4)
    ]

    system = BookingSystem(movies)
    system.run()


if __name__ == "__main__":
    main()
