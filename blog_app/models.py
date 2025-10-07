from django.db import models

# Create your models here.
class Post(models.Model):
    title = models.CharField(max_length=256)
    content=models.TextField()
    author =models.ForeignKey("auth.User", on_delete=models.CASCADE)
    created_at =models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    published_at = models.DateTimeField(null=True, blank=True)

    # published_at => datetime xa => null xaina
    # published_at => datetime xaina => null xa 

    def __str__(self):
        return self.title
    # this function is used to show title in the admin panel
    
    # 1 - 1 Relationship
    # 1 user can have only 1 profile => 1
    # 1 profile is associated to only 1 user => 1
    # OneToOneField() => Any Model

    ## 1 - M Relationship
    # 1 user can add M post => M
    # 1 post is associated to only 1 user => 1
    # In django use ForeignKey() => use in Many side Model

    ## M - M Relationship
    # 1 student can learn from M teachers => M
    # 1 teacher can teach M students => M
    # ManyToManyField() => Any Place

# any changes in models.py then you should follow these two steps:
# 1. python manage.py makemigrations     => it tracks the changes and keep in a file
# 2. python manage.py migrate     => file to run which made during makemigrations 

