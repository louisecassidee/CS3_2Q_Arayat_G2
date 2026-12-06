#Olaso, Aurasia Klayre L.

class MovieWatchList:
  def __init__(self, name="My Watchlist"):
    self.name = name
    self.movies = []

  def add(self, movie):
    """Adds a Movie object to the collection."""
    self.movies.append(movie)

  def getBy(self, title):
    """Retrieves a Movie object matching the given title (case-insensitive), or None if not found."""
    for movie in self.movies:
      if movie.title.lower() == title.lower():
        return movie
        
  def getAll(self):
    """Returns the list of all Movie objects in the collection."""
    return self.movies

  def removeBy(self, title):
    """Removes a Movie object matching the given title. Returns True if removed, False other wise."""
    for index, movie in enumerate(self.movies):
      if movie.title.lower() == title.lower():
        del self.movies[index]
        return True
    return False

  def count(self):
    """Returns the number of movies currently in the collection."""
    return len(self.movies)
