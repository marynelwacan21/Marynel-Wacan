from django.contrib import admin

from .models import Author, Members, Books, BorrowRecords

admin.site.register(Author)
admin.site.register(Members)
admin.site.register(Books)
admin.site.register(BorrowRecords)

