from app.models import Author
from rest_framework.response import Response
from rest_framework import generics, status
from app.serializers import AuthorSerializer

class AuthorCreateApi(generics.CreateAPIView):
    queryset            = Author.objects.all()
    serializer_class    = AuthorSerializer

    def post(self, request, *args, **kwargs):
        try:
            serializer = self.serializer_class(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response({
                        "provided_by"   : "Book Project",
                        "message"       : "Author created",
                        "status"        : "201",
                        "success"       : True,
                    },status=status.HTTP_201_CREATED
                )
            return Response({
                "provided_by"   : "Book Project",
                "message"       : "Author not created",
                "status"        : "400",
                "success"       : False,
                "error"         : serializer.errors
                },status=status.HTTP_400_BAD_REQUEST
            )
        except Exception as e:
            return Response({
                "provided_by"   : "Book Project",
                "message"       : "Author not created",
                "status"        : "400",
                "success"       : False,
                "error"         : str(e)
            },status=status.HTTP_400_BAD_REQUEST)