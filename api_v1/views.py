from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from drf_spectacular.utils import extend_schema, OpenApiParameter
from .services import get_unified_data

class UnifiedAPIView(APIView):
    # This block fixes the "No Parameters" issue in Swagger
    @extend_schema(
        parameters=[
            OpenApiParameter(
                name='location', 
                description='Enter a Country (e.g., Philippines) or a City (e.g., Cagayan de Oro)', 
                required=True, 
                type=str
            ),
        ],
        responses={200: dict, 400: dict, 404: dict}
    )
    def get(self, request):
        location = request.query_params.get('location')
        
       
        if not location:
            return Response(
                {"error": "Please provide a 'location' parameter. Example: ?location=Philippines"}, 
                status=status.HTTP_400_BAD_REQUEST
            )

        data, error = get_unified_data(location)
        

        if error:
            return Response({"error": error}, status=status.HTTP_404_NOT_FOUND)

        return Response(data, status=status.HTTP_200_OK)