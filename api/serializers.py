from rest_framework import serializers
from events.models import Event
from complaints.models import Complaint
from classifieds.models import Classified
from helpers.models import Helper

# 1. Event Serializer
class EventSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='created_by.username', read_only=True)
    
    class Meta:
        model = Event
        fields = ['id', 'title', 'description', 'event_date', 'location', 'username']

# 2. Complaint Serializer
class ComplaintSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    
    class Meta:
        model = Complaint
        fields = ['id', 'title', 'category', 'status', 'description', 'username', 'created_at']

# 3. Classified Serializer
class ClassifiedSerializer(serializers.ModelSerializer):
    seller_name = serializers.CharField(source='seller.username', read_only=True)
    
    class Meta:
        model = Classified
        fields = ['id', 'item_name', 'price', 'category', 'description', 'seller_name', 'is_sold', 'posted_at']

# 4. Helper Serializer
class HelperSerializer(serializers.ModelSerializer):
    class Meta:
        model = Helper
        fields = '__all__'