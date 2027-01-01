from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Count, F, Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render

from devtools.models import DevTool

from .forms import IdeaForm
from .models import Idea, IdeaStar

IDEAS_PER_PAGE = 4

# sort 값: (이름, 정렬 기준)
SORT_OPTIONS = {
    'newest': ('최신순', ['-created_at']),
    'oldest': ('등록순', ['created_at']),
    'star': ('찜하기순', ['-star_count', '-created_at']),
    'name': ('이름순', ['title']),
    'interest': ('관심도순', ['-interest', '-created_at']),
}


def get_starred_ids(user):
    if not user.is_authenticated:
        return set()
    return set(IdeaStar.objects.filter(user=user).values_list('idea_id', flat=True))


def get_list_context(request):
    keyword = request.GET.get('keyword', '').strip()
    devtool_id = request.GET.get('devtool', '')
    sort = request.GET.get('sort', 'newest')
    if sort not in SORT_OPTIONS:
        sort = 'newest'

    ideas = Idea.objects.select_related('devtool').annotate(star_count=Count('stars'))

    if keyword:
        ideas = ideas.filter(
            Q(title__icontains=keyword)
            | Q(content__icontains=keyword)
            | Q(devtool__name__icontains=keyword)
        )
    if devtool_id.isdecimal():
        ideas = ideas.filter(devtool_id=devtool_id)

    ideas = ideas.order_by(*SORT_OPTIONS[sort][1])
    paginator = Paginator(ideas, IDEAS_PER_PAGE)

    return {
        'page_obj': paginator.get_page(request.GET.get('page')),
        'starred_ids': get_starred_ids(request.user),
        'keyword': keyword,
        'devtool_id': devtool_id,
        'sort': sort,
    }


def idea_list(request):
    context = get_list_context(request)
    context['sort_choices'] = [(key, option[0]) for key, option in SORT_OPTIONS.items()]
    context['devtools'] = DevTool.objects.order_by('name')
    return render(request, 'ideas/idea_list.html', context)


def idea_search(request):
    # ajax 검색용, 카드 목록 부분만 응답
    return render(request, 'ideas/_idea_results.html', get_list_context(request))


def idea_detail(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    context = {
        'idea': idea,
        'star_count': idea.stars.count(),
        'starred_ids': get_starred_ids(request.user),
    }
    return render(request, 'ideas/idea_detail.html', context)


@login_required
def idea_create(request):
    if request.method == 'POST':
        form = IdeaForm(request.POST, request.FILES)
        if form.is_valid():
            idea = form.save(commit=False)
            idea.author = request.user
            idea.save()
            return redirect('ideas:detail', pk=idea.pk)
    else:
        form = IdeaForm()
    has_devtools = DevTool.objects.exists()
    return render(request, 'ideas/idea_form.html', {'form': form, 'has_devtools': has_devtools})


@login_required
def idea_update(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    if request.method == 'POST':
        form = IdeaForm(request.POST, request.FILES, instance=idea)
        if form.is_valid():
            form.save()
            return redirect('ideas:detail', pk=pk)
    else:
        form = IdeaForm(instance=idea)
    has_devtools = DevTool.objects.exists()
    context = {'form': form, 'idea': idea, 'has_devtools': has_devtools}
    return render(request, 'ideas/idea_form.html', context)


@login_required
def idea_delete(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    if request.method == 'POST':
        idea.delete()
        return redirect('ideas:list')
    return render(request, 'ideas/idea_delete.html', {'idea': idea})


@login_required
def idea_star(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    if request.method != 'POST':
        return redirect('ideas:detail', pk=pk)

    star, created = IdeaStar.objects.get_or_create(user=request.user, idea=idea)
    if not created:  # 이미 찜한 상태면 취소
        star.delete()
    return JsonResponse({'starred': created, 'star_count': idea.stars.count()})


@login_required
def idea_interest(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    if request.method != 'POST':
        return redirect('ideas:detail', pk=pk)

    change = request.POST.get('change')
    target = Idea.objects.filter(pk=pk)
    if change == 'up':
        target.update(interest=F('interest') + 1)
    elif change == 'down':
        target.filter(interest__gt=0).update(interest=F('interest') - 1)
    else:
        return JsonResponse({'error': '잘못된 요청입니다.'}, status=400)

    idea.refresh_from_db()
    return JsonResponse({'interest': idea.interest})
