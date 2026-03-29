from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import QuoteSerializer
from .services import get_random_quote


class QuoteRandomAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        language = request.query_params.get("lang")

        quote = get_random_quote(language=language)

        if not quote:
            return Response({"detail": "No quotes available"}, status=404)

        return Response(QuoteSerializer(quote).data)