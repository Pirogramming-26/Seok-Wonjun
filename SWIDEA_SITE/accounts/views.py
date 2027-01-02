from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from ideas.models import Idea
from ideas.views import get_starred_ids

from .forms import SignupForm


def signup(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # 가입 후 바로 로그인
            return redirect('ideas:list')
    else:
        form = SignupForm()
    return render(request, 'accounts/signup.html', {'form': form})


@login_required
def mypage(request):
    ideas = Idea.objects.select_related('devtool')
    context = {
        'my_ideas': ideas.filter(author=request.user).order_by('-created_at'),
        'starred_ideas': ideas.filter(stars__user=request.user).order_by('-stars__created_at'),
        'starred_ids': get_starred_ids(request.user),
    }
    return render(request, 'accounts/mypage.html', context)
