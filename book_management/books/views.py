from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Books

class BookListView(ListView):
    model = Books
    template_name = 'book_list.html'
    context_object_name = 'books'

class BookCreateView(CreateView):
    model = Books
    template_name = 'book_form.html'
    fields = ['book_name', 'author', 'publisher', 'year_of_publication']
    success_url = reverse_lazy('book_list')

class BookUpdateView(UpdateView):
    model = Books
    template_name = 'book_form.html'
    fields = ['book_name', 'author', 'publisher', 'year_of_publication']
    success_url = reverse_lazy('book_list')

class BookDeleteView(DeleteView):
    model = Books
    template_name = 'book_confirm_delete.html'
    success_url = reverse_lazy('book_list')