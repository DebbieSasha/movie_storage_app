MENU_PROMPT = "\nEnter 'a' to add a movie, 'l' to see your movies, 'f' to find a movie by title, or 'q' to quit: "

movies = []


def add_movie():
    title = input("Enter the movie title: ")
    director = input("Enter the movie director: ")
    year = input("Enter the movie release year: ")

    movies.append({
        "title": title,
        "director": director,
        "year": year
    })


def show_movies():
    for movie in movies:
        print_movie(movie)


def print_movie(movie):
    print(f"Title: {movie['title']}")
    print(f"Director: {movie['director']}")
    print(f"Release year: {movie['year']}")
    print()  # spacing


def find_movie():
    search_title = input("Enter movie title you're looking for: ").lower()

    for movie in movies:
        if movie["title"].lower() == search_title:
            print_movie(movie)


user_options = {
    "a": add_movie,
    "l": show_movies,
    "f": find_movie
}


def menu():
    selection = input(MENU_PROMPT).lower()

    while selection != "q":
        if selection in user_options:
            user_options[selection]()
        else:
            print("Wrong input, try again!")

        selection = input(MENU_PROMPT).lower()


menu()