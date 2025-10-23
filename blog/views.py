from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import F
from random import choices
from blog.models import Quote
from blog.forms import QuoteForm


def home(request):
    quotes = Quote.objects.all()
    if quotes:
        weights = [q.weight for q in quotes]
        random_quote = choices(quotes, weights=weights, k=1)[0]
        random_quote.views = F('views') + 1
        random_quote.save()
        random_quote.refresh_from_db()
    else:
        random_quote = None

    return render(request, 'hom.html', {'quote': random_quote})


def add_quote(request):
    if request.method == 'POST':
        form = QuoteForm(request.POST)
        if form.is_valid():
            text = form.cleaned_data['text']
            source = form.cleaned_data['source']

            # Проверка: не больше 3 цитат от одного источника
            if Quote.objects.filter(source=source).count() >= 3:
                form.add_error('source', 'У этого источника уже есть 3 цитаты.')
            elif Quote.objects.filter(text=text).exists():
                form.add_error('text', 'Такая цитата уже существует.')
            else:
                form.save()
                return redirect('home')
    else:
        form = QuoteForm()
    return render(request, 'blog/add_quote.html', {'form': form})


def like_quote(request, quote_id):   
    quote = get_object_or_404(Quote, id=quote_id)
    quote.likes = F('likes') + 1
    quote.save()
    return redirect('home')


def dislike_quote(request, quote_id):
    quote = get_object_or_404(Quote, id=quote_id)
    quote.dislikes = F('dislikes') + 1
    quote.save()
    return redirect('home')


def top_quotes(request):
    quotes = Quote.objects.order_by('-likes')[:10]
    return render(request, 'blog/top_quotes.html', {'quotes': quotes})
