from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status # Make sure this is imported
from .services import get_unified_data

class UnifiedAPIView(APIView):
    def get(self, request):
        location = request.query_params.get('location')

        # 400 Bad Request
        if not location:
            return Response({"error": "Missing parameter"}, status=status.HTTP_400_BAD_REQUEST)

        data, error = get_unified_data(location)

        if error:
            # CHECK THE ERROR MESSAGE HERE
            if "Connection" in error or "CRITICAL" in error:
                # THIS IS THE 500 YOU NEED
                return Response({"error": error}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
            
            # This remains 404 for missing locations like "123"
            return Response({"error": error}, status=status.HTTP_404_NOT_FOUND)

        return Response(data, status=status.HTTP_200_OK)