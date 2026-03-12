from rest_framework import serializers
from .models import Equipement, EquipementPhoto

class EquipementPhotoSerializer(serializers.ModelSerializer):
    image = serializers.ImageField(use_url=True) 
    class Meta:
        model = EquipementPhoto
        fields = ['id', 'image']
class EquipementSerializer(serializers.ModelSerializer):
    photos=EquipementPhotoSerializer(many=True, read_only=True)
    class Meta:
        model  = Equipement
        fields = '__all__'
       
