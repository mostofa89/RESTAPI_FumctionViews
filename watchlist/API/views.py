from django.shortcuts import get_object_or_404
from .serializers import MovieSerializer
from watchlist.models import Movie
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

# @api_view(['GET'])
# def movie_list(request):
#     movies = Movie.objects.filter(is_active=True) # python Model
#     serializer = MovieSerializer(movies, many=True) # Django REST Framework Serializer
#     return Response(serializer.data) # Python Object to JSON Response



@api_view(['GET', 'POST'])
def movie_list(request):
    if request.method == 'GET':
        movie_list = Movie.objects.filter(is_active=True)  # python Model
        serializer = MovieSerializer(movie_list, many=True)  # Django REST Framework Serializer
        return Response(serializer.data)
    

    elif request.method == 'POST':
        serializer = MovieSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
# PUT use to Update whole onject
# PATCh use to update perticular field
# DELETE use to delete object
# GET use to fetch object
def movie_details(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    if request.method == 'GET':
        serializer = MovieSerializer(movie)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    elif request.method == 'PUT':
        serializer = MovieSerializer(movie, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'PATCH':
        serializer = MovieSerializer(movie, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE':
        movie.delete()
        return Response({'message': 'Movie deleted successfully'})