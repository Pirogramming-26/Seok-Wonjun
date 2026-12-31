from django.shortcuts import get_object_or_404, render
from .models import Director, Review

# 주소에 담기는 값: (화면에 보이는 이름, order_by에 넣을 기준)
SORT_OPTIONS = {
    'title': ('제목순', ['title']),
    'rating': ('별점순', ['-rating', 'title']),
    'running_time': ('러닝타임순', ['running_time', 'title']),
}


def review_list(request):
    sort = request.GET.get('sort', 'title')
    genre = request.GET.get('genre', '')
    keyword = request.GET.get('keyword', '').strip()

    # 목록에 없는 정렬 값이 들어오면 제목순으로 보여 준다.
    if sort not in SORT_OPTIONS:
        sort = 'title'

    reviews = Review.objects.all()

    if genre:
        reviews = reviews.filter(genre=genre)
    if keyword:
        reviews = reviews.filter(title__contains=keyword)

    fields = SORT_OPTIONS[sort][1]
    reviews = reviews.order_by(*fields)

    context = {
        'reviews': reviews,
        'sort': sort,
        'genre': genre,
        'keyword': keyword,
        'sort_choices': [(key, option[0]) for key, option in SORT_OPTIONS.items()],
        'genre_choices': Review.GENRE_CHOICES,
    }
    return render(request, 'reviews/review_list.html', context)


def review_detail(request, review_id):
    review = get_object_or_404(Review, id=review_id)
    return render(request, 'reviews/review_detail.html', {'review': review})


def director_detail(request, director_id):
    director = get_object_or_404(Director, id=director_id)
    context = {
        'director': director,
        'reviews': director.reviews.order_by('-release_year'),
    }
    return render(request, 'reviews/director_detail.html', context)
