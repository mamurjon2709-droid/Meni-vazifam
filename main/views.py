from django.views.generic import ListView
from django.db.models import Q
from .models import Book


class BookListView(ListView):
    model = Book
    template_name = "main/books.html"
    context_object_name = "books"
    paginate_by = 5

    def get_queryset(self):
        q = self.request.GET.get('q')

        books = Book.objects.all()

        if q:
            books = books.filter(
                Q(title__icontains=q) |
                Q(author__icontains=q)
            )

        return books