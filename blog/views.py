from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Blog, Comment
from .serializers import BlogSerializer, CommentSerializer
from rest_framework.filters import SearchFilter
from rest_framework.views import APIView

class ProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self,request):
        return Response({"message": f"Hello {request.user}!"})

# Create your views here.
class BlogViewSet(viewsets.ModelViewSet):
    """
    Provides:
    -list: GET /blogs/ -> view all blog posts
    -retrieve: GET /blogs/{id}/ -> view a single blog with comments
    -create: POST /blogs/ -> create a blog post
    -update/partial_update/destroy are available too
    """
    queryset = Blog.objects.all().order_by('-created_at')
    serializer_class =  BlogSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [SearchFilter]
    search_fields = ['author', 'title', 'content']

    @action(detail=False, methods=['get'], url_path=r'author/(?P<author_name>[^/.]+)')
    def by_author(self, request, author_name=None):
        qs = Blog.objects.filter(author=author_name).order_by('-created_at')
        page = self.paginate_queryset(qs)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = self.get_serializer(qs, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'],url_path='comments')
    def list_comments(self, request, pk=None):
        blog = self.get_object()
        comments = blog.comments.all().order_by('created_at')
        serializer = CommentSerializer(comments, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'],url_path='comments')
    def add_comment(self, request, pk=None):
        blog = self.get_object()
        serializer = CommentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(blog=blog)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)