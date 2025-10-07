from django import forms 
from blog_app.models import Post


class PostForm(forms.ModelForm):

    class Meta:
        model=Post
        fields=["title", "content"]



    # what forms can do ?
    # =>> forms is used to take the data form the users and also check the date wheather it is wrong or right.
    # GET request form dekhaune 
    # POST request save the data 