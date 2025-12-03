from rest_framework import viewsets, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from django.shortcuts import get_object_or_404

# Import Models & Serializers
from events.models import Event
from complaints.models import Complaint
from classifieds.models import Classified
from helpers.models import Helper
from .serializers import EventSerializer, ComplaintSerializer, ClassifiedSerializer, HelperSerializer

# ==========================================
# 1. EVENT VIEWSET (Needs created_by)
# ==========================================
class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.all().order_by('-event_date')
    serializer_class = EventSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    # ✅ ADD THIS METHOD
    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


# ==========================================
# 2. COMPLAINT VIEWSET (Needs user) -> THIS FIXES YOUR ERROR
# ==========================================
class ComplaintViewSet(viewsets.ModelViewSet):
    queryset = Complaint.objects.all().order_by('-created_at')
    serializer_class = ComplaintSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    # ✅ ADD THIS METHOD
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


# ==========================================
# 3. CLASSIFIED VIEWSET (Needs seller)
# ==========================================
class ClassifiedViewSet(viewsets.ModelViewSet):
    queryset = Classified.objects.filter(is_sold=False).order_by('-posted_at')
    serializer_class = ClassifiedSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    # ✅ ADD THIS METHOD
    def perform_create(self, serializer):
        serializer.save(seller=self.request.user)


# ==========================================
# 4. HELPERS (Manual APIView - No change needed here)
# ==========================================
class HelperListAPI(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get(self, request):
        helpers = Helper.objects.all()
        serializer = HelperSerializer(helpers, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = HelperSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class HelperDetailAPI(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_object(self, pk):
        return get_object_or_404(Helper, pk=pk)

    def get(self, request, pk):
        helper = self.get_object(pk)
        serializer = HelperSerializer(helper)
        return Response(serializer.data)

    def patch(self, request, pk):
        helper = self.get_object(pk)
        serializer = HelperSerializer(helper, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        helper = self.get_object(pk)
        helper.delete()
        return Response({"message": "Helper deleted successfully"}, status=status.HTTP_204_NO_CONTENT)