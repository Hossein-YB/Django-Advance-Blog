from django.db import models


class Post(models.Model):
    '''
    this is a class for define posts for blog app
    '''
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    image = models.ImageField(null=True, blank=True)
    title = models.CharField(max_length=250)
    content = models.TextField(null=True)
    status = models.BooleanField(default=False)
    category = models.ForeignKey('Category', on_delete=models.SET_NULL, null=True)

    published_date = models.DateTimeField(null=True)
    create_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)

    def __set__(self):
        return self.title 


class Category(models.Model):
    name = models.CharField(max_length=250)

    def __set__(self):
        return self.name