from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    MALE = 'male'
    FEMALE = 'female'
    OTHER = 'other'

    GENDER_CHOICES = [
        (MALE, 'Мужской'),
        (FEMALE, 'Женский'),
        (OTHER, 'Другое'),
    ]

    email = models.EmailField(unique=True, verbose_name='Адрес почты')
    avatar = models.ImageField(upload_to='avatars/', verbose_name='Аватар')
    bio = models.TextField(blank=True, verbose_name='Информация о пользователе')
    phone = models.CharField(max_length=20, blank=True, verbose_name='Номер телефона')
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, blank=True, verbose_name='Пол')
    posts_count = models.PositiveIntegerField(default=0, verbose_name='Количество публикаций')
    following_count = models.PositiveIntegerField(default=0, verbose_name='Количество подписок')
    followers_count = models.PositiveIntegerField(default=0, verbose_name='Количество подписчиков')
    following = models.ManyToManyField(
        'self',
        symmetrical=False,
        related_name='followers',
        blank=True,
        verbose_name='Подписки',
    )

    def update_counters(self):
        """Пересчитывает счётчики по реальным данным, чтобы они не расходились с базой."""
        self.posts_count = self.posts.count()
        self.following_count = self.following.count()
        self.followers_count = self.followers.count()
        self.save(update_fields=['posts_count', 'following_count', 'followers_count'])

    def __str__(self):
        return self.username