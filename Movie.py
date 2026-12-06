"""
Calaunan, Vernice Ilithyia N.
"""
class Movie:
    def __init__(self, title, director, genre, release_year, rating, status):
        self.title = title
        self.director = director
        self.genre = genre
        self.release_year = release_year
        self.rating = rating
        self.status = status

    def __str__(self):
        return f"{self.title} - {self.director}"
