from django.conf import settings
from django.db import models

from devtools.models import DevTool


class Idea(models.Model):
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='ideas',
        verbose_name='작성자',
    )
    title = models.CharField('아이디어명', max_length=100)
    image = models.ImageField('이미지', upload_to='ideas/')
    content = models.TextField('아이디어 설명')
    interest = models.PositiveIntegerField('아이디어 관심도', default=0)
    devtool = models.ForeignKey(
        DevTool,
        on_delete=models.SET_NULL,  # 개발툴을 지워도 아이디어는 유지
        null=True,
        related_name='ideas',
        verbose_name='예상 개발툴',
    )
    created_at = models.DateTimeField('등록일', auto_now_add=True)

    def __str__(self):
        return self.title


class IdeaStar(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='stars',
    )
    idea = models.ForeignKey(Idea, on_delete=models.CASCADE, related_name='stars')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['user', 'idea'], name='unique_idea_star'),
        ]

    def __str__(self):
        return f'{self.user} ★ {self.idea}'
