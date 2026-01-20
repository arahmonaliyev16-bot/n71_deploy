from django.urls import path
from configapp.views import *

urlpatterns = [
    path('salom/',salom),
    path('index/',index),
    # path('', HomeNews.as_view(), name='home'),
    path('add_news/', add_news, name="add_news"),
]