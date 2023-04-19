class library:
    def __init__(self):
        pass
class showlibrary(library):
    def __init__(self):
        self.books = []
        self.nobooks = 0
    def addbook(self,book):
        self.books.append(book) 
        self.nobooks = len(self.books)
    # def printbooks(self):
    #     for i in books:
    #         print(i)
    def show(self):
        print(f"The no. of books is {self.nobooks}")
        for i in self.books:
            print(i)

# books = ["book1","book2","book3","book4","book5","book6","book7"]
l = showlibrary()
l.addbook("book1")
l.addbook("book2")
l.addbook("book3")
l.addbook("book4")
l.addbook("book5")
l.show()
# no_of_books = len(books)

# print(no_of_books)