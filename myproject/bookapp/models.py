from django.db import models


class Book(models.Model):
    title = models.CharField(max_length=20, verbose_name="タイトル")
    author = models.CharField(max_length=10, verbose_name="著者")
    publication_date = models.DateField(verbose_name="出版日")
    cover_image = models.ImageField(
        upload_to="book_covers/", blank=True, null=True, verbose_name="表紙画像"
    )

    def __str__(self) -> str:
        return self.title
