from django.forms import ModelForm
from .models import Books
class BookForm(ModelForm):
    class Meta:
        model = Books
        fields = ['book_name', 'author', 'publisher', 'year_of_publication']