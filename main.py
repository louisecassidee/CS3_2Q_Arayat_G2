#Panganiban, Louise Cassidy D.

from Calaunan import Movie 
from Olaso import MovieWatchList

def main():
    watchlist = MovieWatchList()
    while True:
        print("---MOVIE WATCHLIST MENU:---")
        print(f"1. Add\n2. Get\n 3. Get all\n 4. Remove\n 5. Count\n 6. Exit")
        
        choice = input("Select an action (Type 1-6 only)")
        
        
        if choice == ("1"):
            title = input("Enter film title:")
            director = input("Enter film director/s:")
            genre = input("Enter film genre:")
            release_year = input("Enter release year:")
            rating = input("Enter rating:")
            watchq = input("Enter status (Completed / To Watch):")
            new_movie = Movie(title, director, genre, release_year, rating, watchq)
            watchlist.add(new_movie)
            print(f"Added {title} to watchlist")
            
            
        elif choice == ("2"):
            search_title = input("Enter film title:")
            find = watchlist.getBy(search_title)
            
            if find is not None:
                print("Movie found:")
                print(f"Title: {find.title}")
                print(f"Directed by: {find.director}")
                print(f"Genre: {find.genre}")
                print(f"Release date: {find.release_year}")
                print(f"Rating: {find.rating}")
                print(f"Status: {find.status}")
            else:
                print(f"Title {search_title} not found in watchlist")
                
                
        elif choice == ("3"):
            movies = watchlist.getAll()
            
            if not movies:
                print("Your watchlist is currently empty")
            else:
                print(f"---{watchlist.name}---")
                for movie in movies:
                    print(movie)
                    
                    
        elif choice == ("4"):
            remove_title = input("Enter film title to remove: ")
            removed = watchlist.removeBy(remove_title)
            
            if removed:
                print(f"Removed {remove_title} from watchlist")
            else:
                print(f"Title {remove_title} not found in watchlist")
                
        elif choice == ("5"):
            total = watchlist.count()
            print(f"Total movies in watchlist: {total}")
            
        elif choice == ("6"):
            print("Closing watchlist.")
            break
        
        else:
            print("Invalid choice. Type 1,2, 3, 4, 5, or 6 only.")
            
if __name__ == "__main__":
    main()
            
                
                
                
                
                
                
                
                
                
                
                
                
                
                
                
                
                
                
