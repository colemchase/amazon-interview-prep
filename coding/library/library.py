## Library ##

# add/remove books from library
# search for books by title or author
# register library members
# allow members to borror or return books
# track book availability

## Core Entities ##
# Library, Book, Member

## Extendibility ##
# More than one library?
# Members have an id for each library?? (library card)
# Change Books barcode

class Book:
    - title: str
    - author: str
    - barcode: int
    - reserved: Boolean


class Member:
    - name: str



class Library:
    - books: Map<int, Book>     # barcode -> book
    - members: [Member]

    + addBook() -> Boolean
    + removeBook() -> Boolean
    + searchTitle() -> list[Book]
    + searchAuthor() -> list[Book]

    + registerMember() -> Boolean
    + isBookAvailable() -> Boolean
    + reserveBook() -> Boolean


    def addBook(self, book: Book):
        """
        Core Logic
        1. given book, add to library, return True
        
        Edge Case:
        1. Book already exists in library, return False
        """
        if barcode in self.books:
            return False

        self.books[barcode] = book
        return True


    def removeBook(self, book: Book):
            """
            Core Logic
            1. given book, remove from library, return True
            
            Edge Case:
            1. Book doesnt exists in library, return False
            """
            if book.barcode in self.books:
                del self.books[book.barcode]
                return True
            
            return False

    
    def searchTitle(self, title: str):
        """
        Core Logic
        1. Loop thru all books
        2. Books containing title are appended to result
        
        Edge:
        1. No books found or in library, return empty list
        2. Multiple copies of books, retuen all since reserved attribute is important
        """
        res = []
        for b in self.books.values():
            if title in b.title:
                res.append(b)
        return res

    def searchAuthor(self, author: str):
        """
        Core Logic
        1. Loop thru all books
        2. Books containing author are appended to result
        
        Edge:
        1. No books found or in library, return empty list
        2. Multiple copies of books, retuen all since reserved attribute is important
        """
        res = []
        for b in self.books.values():
            if author in b.author:
                res.append(b)
        return res
    

    def registerMember(self, member: Member):
        """
        Core Logic
        1. Given a member, add them to the library's members list, return True
        
        Edge:
        1. Member already in library's member list -> False
        """

        for m in self.members:
            if m.name == member.name:
                return False
        self.members.append(member)
        return True


    def isAvailable(self, book: Book):
        """
        Core Logic
        1. Find book with barcode
        2. Return the books reserved status

        EC
        1. Book does not exist, return False
        """
        if book.barcode in self.books:
            return self.books[book.barcode].barcode
        return False

    def reserveBook(self, book: Book):
        """
        Core Logic:
        1. check if book is reserved
        2. reserve the book

        EC
        1. Book does not exist return False
        """
        if book.barcode in self.books:
            if not self.books[book.barcode].reserved:
                self.books[book.barcode].reserved = True
                return True
        return False

    def returnBook(self, book: Book):
        """
        Core Logic 
        1. Check book is exists and is reserved
        2. Mark book as unreserved
        3. Return True

        EC
        1. barcode does not match any books, return False
        2. book already not reserved
        """
        if book.barcode in self.books:
            if self.books[book.barcode].reserved:
                self.books[book.barcode].reserved = False
                return True
        return False