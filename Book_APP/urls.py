from django.contrib import admin
from django.urls import path
from Book_APP.views import BookAPIView, BookAPIbyTitle, BookAPIbyAuthor,BookAPIbyGenere
#BookDetails




urlpatterns = [
    path('Book_API_View/',BookAPIView.as_view(),name='Book_API_View'),
    path('Book_API_by_title/<str:title>/',BookAPIbyTitle.as_view(),name='Book_API_by_title'),
    path('Book_API_by_author/<str:author>/',BookAPIbyAuthor.as_view(),name='Book_API_by_author'),
    path('Book_API_by_genere/<str:genere>/',BookAPIbyGenere.as_view(),name='Book_API_by_genere'),


    # post methods
    # path('book_details/',BookDetails.as_view(),name='book-details'),
]
