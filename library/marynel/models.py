from django.db import models

# 1. Define Author first so Books can reference it
class Author(models.Model):
    author_name = models.CharField(max_length=100)
    email = models.EmailField()

    def __str__(self):
        return self.author_name

# 2. Define Members (referenced by BorrowRecords)
class Members(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField(max_length=50) # Changed to EmailField for better validation
    phone_number = models.CharField(max_length=15) # Changed to CharField; Integers strip leading zeros

    def __str__(self):
        return self.name

# 3. Define Books (referencing Author)
class Books(models.Model):
    title = models.CharField(max_length=50)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)

    def __str__(self):
        return self.title

# 4. Define BorrowRecords (referencing both Members and Books)
class BorrowRecords(models.Model):
    borrow_date = models.DateTimeField(auto_now_add=True)
    return_date = models.DateTimeField(null=True, blank=True)
    member = models.ForeignKey(Members, on_delete=models.CASCADE) # Changed field name from 'name' to 'member' for clarity
    book = models.ForeignKey(Books, on_delete=models.CASCADE)    # Changed field name from 'title' to 'book' for clarity

    def __str__(self):
        return f"{self.member.name} borrowed {self.book.title}"