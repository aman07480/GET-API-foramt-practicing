from django.shortcuts import render

# Create your views here.
from rest_framework.generics import GenericAPIView
from rest_framework.response import Response
from rest_framework import status
from Book_APP.models import Book 
from .serializer import BookSerializer

class BookAPIView(GenericAPIView):
    def get(self , request):
        try:
            book=Book.objects.all()
            if not book:
                return Response({"message":"no data found"},status=status.HTTP_404_NOT_FOUND)
            serializer=BookSerializer(book,many=True)
            return Response(serializer.data,status=status.HTTP_200_OK)  
        except Exception as e:
            return Response (serializer.data,status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
class BookAPIbyTitle(GenericAPIView):
    def get(self,request,title):
        try:
            queryset=Book.objects.filter(title=title)
            if not queryset:
                return Response({"message":"no data found"},status=status.HTTP_404_NOT_FOUND)
            serializer=BookSerializer(queryset,many=True)
            return Response(serializer.data,status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error":str(e)},status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class BookAPIbyAuthor(GenericAPIView):
    def get(self,request,author):
        try:
            queryset=Book.objects.filter(author=author)
            if not queryset:
                return Response({"message":"no data found"},status=status.HTTP_404_NOT_FOUND)
            serializer=BookSerializer(queryset,many=True)
            return Response(serializer.data,status=status.HTTP_200_OK)
        except Exception as e:
            return Exception ({"error":str(e)},status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
class BookAPIbyGenere(GenericAPIView):
    def get(self,request,genere):
        try:
            queryset=Book.objects.filter(genere=genere)
            if not queryset:
                return Response ({"message":"no data found"},status=status.HTTP_404_NOT_FOUND)
            serializer=BookSerializer(queryset,many=True)
            return Response(serializer.data,status=status.HTTP_200_OK)
        except Exception as e:
                return Response ({"error":str(e)},status=status.HTTP_500_INTERNAL_SERVER_ERROR) 
 
# class BookDetails(GenericAPIView):
#     def post(self, request):
#         try:
#             serializer = BookSerializer(data = request.data)
#             if serializer.is_valid():
#                 serializer.save()
#                 return Response({'message':'Book added successfully...!'}, status = status.HTTP_201_CREATED)
#             return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
#         except Exception as e:
#             return Response({'error':str(e)}, status = status.HTTP_500_INTERNAL_SERVER_ERROR)

