import questionary
from abc import ABC, abstractmethod

class Library:
    def __init__(self):
        self.shelfs = []
        self.books = Shelf("books", self)
        self.movies = Shelf("movies", self)
        self.music = Shelf("music", self)

class Shelf:
    def __init__(self, mediaType: str, library: Library):
        self.mediaType = mediaType
        self.__content = []
        library.shelfs.append(self)

    def addMedia(self, type: str):
        name = str(input(f"Please enter the name of the {type}: "))
        if type == "book":
            author = str(input(f"Please enter the {type}'s author: "))
        elif type == "movie":
            author = str(input(f"Please enter the {type}'s director: "))
        elif type == "song":
            author = str(input(f"Please enter the {type}'s artist/producer: "))

        genre = questionary.autocomplete(f"Please enter the {type}'s genre: ", choices=["action", "adventure", "classics", "comedy", "crime/mystery", "drama", "fantasy", "historical", "horror", "romance", "science" "fiction",  "thriller"]).ask()
        
        date = str(input(f"Please enter the {type}'s release/publishing date: "))

        if self.mediaType == "books":
            numberOfPages = int(input("Please enter the book's number of pages: "))
            self.addBook(name, author, genre, date, numberOfPages)

            Menu()

        elif self.mediaType == "movies":
            duration = int(input("Please enter the movie's duration (in minutes): "))
            self.addMovie(name, author, genre, date, duration)

            Menu()

        else:
            duration = int(input("Please enter the song's duration (in minutes): "))
            self.addSong(name, author, genre, date, duration)

            Menu()

    def addBook(self, name: str, author: str, genre: str, date: str, numberOfPages: int):
        self.__content.append(Book(name, author, genre, date, numberOfPages))

    def addMovie(self, name: str, director: str, genre: str, date:str,  duration: int):
        self.__content.append(Movie(name, director, genre, date, duration))

    def addSong(self, name:str, artist: str, genre: str, date: str, duration: int):
        self.__content.append(Song(name, artist, genre, date, duration))

    def getContentObjects(self):
        return self.__content

    def getContent(self):
        for i, media in enumerate(self.__content, start=1):
            print(f"{i}. {media.overview()} \n")

        Menu()

class Media(ABC):
    @abstractmethod
    def __init__(self, name: str, author: str, genre: str, date: str):
        self.name = name
        self.author = author
        self.genre = genre
        self.date = date

    @abstractmethod
    def overview(self):
        pass

    def getName(self):
        return self.name
    
    def getAuthor(self):
        return self.author

    def getGenre(self):
        return self.genre

    def getDate(self):
        return self.date

class Book(Media):
    def __init__(self, name: str, author: str, genre: str, date: str, numberOfPages: int):
        super().__init__(name, author, genre, date)

        self.numberOfPages = numberOfPages

    def overview(self):
        return f"{self.getName()} is a {self.getGenre()} book written by {self.getAuthor()} in {self.getDate()}. It has {self.numberOfPages} pages."

class Movie(Media):
    def __init__(self, name: str, director: str, genre: str, date: str, duration):
        super().__init__(name = name, genre = genre, date = date)

        self.duration = duration
        self.director = director

    def overview(self):
        return f"{self.getName()} is a {self.getGenre()} movie directed by {self.director} in {self.getDate()}. It is {self.duration} minutes long."
    
class Song(Media):
    def __init__(self, name: str, artist: str, genre: str, date: str, duration: int):
        super().__init__(name = name, genre = genre, date = date)

        self.artist = artist
        self.duration = duration

    def overview(self):
        return f"{self.getName()} is a {self.getGenre()} song produces by {self.artist} in {self.getDate()}. It is {self.duration} minutes long."
    


myMediaLibrary = Library()

def Search(target: str):
    target = target.strip().lower()

    for shelf in myMediaLibrary.shelfs:
        for media in shelf.getContentObjects():
            if media.name.strip().lower() == target:
                print(f"{media.name} found in Shelf: {shelf.mediaType}")
                print(media.overview())
                return

    print(f"Could not find media: {target} in Media Library")

def Menu():
    print("\n")
    print("Welcome to your Personal Media Library")
    print("\n")

    action = questionary.select("What would you like to do?", choices=("Books Shelf", "Movies Shelf", "Music Shelf", "Search Media", "Exit")).ask()

    if action == "Books Shelf":
        choice = questionary.select("What's next?", choices=("Add new Book", "View Content in Shelf")).ask()

        if choice == "Add new Book":
            myMediaLibrary.books.addMedia("book")

        elif choice == "View Content in Shelf":
            myMediaLibrary.books.getContent()

    elif action == "Movies Shelf":
        choice = questionary.select("What's next?", choices=("Add new Movie", "View Content in Shelf")).ask()
                
        if choice == "Add new Movie":
            myMediaLibrary.movies.addMedia("movie")

        elif choice == "View Content in Shelf":
            myMediaLibrary.movies.getContent()
            Menu()

    elif action == "Music Shelf":
        choice = questionary.select("What's next?", choices=("Add new Song", "View Content in Shelf")).ask()
                
        if choice == "Add new Song":
            myMediaLibrary.music.addMedia("song")

        elif choice == "View Content in Shelf":
            myMediaLibrary.music.getContent()
            Menu()

    elif action == "Search Media":
        target = str(input("Please enter the name of the media: ")).strip().lower()
        Search(target)

        Menu()
        
    else:
        return


Menu()