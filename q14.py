#14. Take names of movies from user till the user enter stop.


take_input = ""
list_of_movies = []
while True:
    take_input = input("enter your all time favourite movies: ").lower()
    if take_input != 'stop':
        list_of_movies.append(take_input)
        print(f"list of movies: {list_of_movies}")
        print("enter 'stop' to exit")
    else:
        break
