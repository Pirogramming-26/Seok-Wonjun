from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Director(models.Model):
    name = models.CharField('이름', max_length=50)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = '감독'
        verbose_name_plural = '감독'


class Review(models.Model):
    # (DB에 저장되는 값, 화면에 보이는 이름)
    GENRE_CHOICES = [
        ('action', 'Action'),
        ('comedy', 'Comedy'),
        ('drama', 'Drama'),
        ('romance', 'Romance'),
        ('sf', 'SF'),
        ('thriller', 'Thriller'),
        ('animation', 'Animation'),
    ]

    title = models.CharField('제목', max_length=100)
    release_year = models.PositiveIntegerField('개봉년도')
    director = models.ForeignKey(
        Director,
        on_delete=models.CASCADE,
        related_name='reviews',
        verbose_name='감독',
    )
    actors = models.CharField('주연', max_length=200)
    genre = models.CharField('장르', max_length=20, choices=GENRE_CHOICES)
    rating = models.DecimalField(
        '별점',
        max_digits=2,
        decimal_places=1,
        validators=[MinValueValidator(0), MaxValueValidator(5)],
        help_text='0.0부터 5.0까지 입력하세요.',
    )
    running_time = models.PositiveIntegerField('러닝타임(분)')
    content = models.TextField('리뷰')

    def __str__(self):
        return self.title

    def running_time_text(self):
        """분으로 저장된 러닝타임을 '2시간 28분' 형태로 바꾼다."""
        hours = self.running_time // 60
        minutes = self.running_time % 60

        if hours == 0:
            return f'{minutes}분'
        if minutes == 0:
            return f'{hours}시간'
        return f'{hours}시간 {minutes}분'

    class Meta:
        verbose_name = '리뷰'
        verbose_name_plural = '리뷰'
