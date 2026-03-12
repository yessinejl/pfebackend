import os

from django.shortcuts import render

# Create your views here.
import qrcode
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Equipement, EquipementPhoto
from .serializers import EquipementSerializer
import uuid
from io import BytesIO

# ── LISTER tous les équipements ──
@api_view(['GET'])
def equipement_list(request):
    equipements = Equipement.objects.all()
     # Filtrage par nom
    nom = request.query_params.get('nom')
    if nom:
        equipements = equipements.filter(nom__icontains=nom)

    # Filtrage par categorie (type)
    statut = request.query_params.get('statut')
    if statut:
        equipements = equipements.filter(statut=statut)

    # Filtrage par prix min et max
    prix_min = request.query_params.get('prix_min')
    prix_max = request.query_params.get('prix_max')
    if prix_min:
        equipements = equipements.filter(prix__gte=prix_min)
    if prix_max:
        equipements = equipements.filter(prix__lte=prix_max)
    serializer = EquipementSerializer(equipements, many=True)
    return Response(serializer.data)


# ── CRÉER un nouvel équipement (photos incluses) ──
@api_view(['POST'])
def equipement_create(request):
    
    # Génération du QR code image
    qr_uuid = str(uuid.uuid4())
    qr = qrcode.make(qr_uuid)
    buffer = BytesIO()
    qr.save(buffer, format='PNG')
    filename = f'qrcodes/{qr_uuid}.png'

    # Créer un dict Python propre depuis zéro
    data = {
        'nom': request.data.get('nom'),
        'description': request.data.get('description'),
        'marque': request.data.get('marque'),
        'modele': request.data.get('modele'),
        'prix': request.data.get('prix'),
        'statut': request.data.get('statut'),
        'valeurRemplacement': request.data.get('valeurRemplacement'),
        'dateAchat': request.data.get('dateAchat') or None,
        'derniereMaintenance': request.data.get('derniereMaintenance') or None,
        'compteurUtilisation': request.data.get('compteurUtilisation'),
        'categorie': request.data.get('categorie'),
        'ficheTechnique': request.data.get('ficheTechnique'),
        'qrCode': filename,
    }

    serializer = EquipementSerializer(data=data)
    print('🔍 data qrCode AVANT serializer =', data['qrCode'])
    if serializer.is_valid():
        equipement = serializer.save()  # ✅ Indentation correcte
        print('🔍 qrCode APRES save =', equipement.qrCode)
        # Sauvegarder l'image physiquement
        filepath = os.path.join('media', filename)  # ✅ Dans le if
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, 'wb') as f:
            f.write(buffer.getvalue())

        # Récupérer toutes les images envoyées
        photos = request.FILES.getlist('photos')  # ✅ Dans le if
        for photo in photos:
            EquipementPhoto.objects.create(
                equipement=equipement,
                image=photo
            )

        # Retourner les données fraîches depuis la base
        updated_serializer = EquipementSerializer(equipement)  # ✅ Dans le if
        return Response(updated_serializer.data, status=status.HTTP_201_CREATED)

    print('ERREURS :', serializer.errors)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)






# ── DÉTAIL d’un équipement ──
@api_view(['GET'])
def equipement_detail_get(request, pk):
    try:
        equip = Equipement.objects.get(pk=pk)
    except Equipement.DoesNotExist:
        return Response({'error': 'Équipement non trouvé'}, status=status.HTTP_404_NOT_FOUND)

    serializer = EquipementSerializer(equip)
    return Response(serializer.data)



















# ── MISE À JOUR COMPLÈTE (PUT) ──
@api_view(['PUT'])
def equipement_update_put(request, pk):
    try:
        equip = Equipement.objects.get(pk=pk)
    except Equipement.DoesNotExist:
        return Response({'error': 'Équipement non trouvé'}, status=status.HTTP_404_NOT_FOUND)

    serializer = EquipementSerializer(equip, data=request.data)
    if serializer.is_valid():
        if not serializer.validated_data.get('qrCode'):
            serializer.validated_data['qrCode'] = str(uuid.uuid4())
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)














# ── MISE À JOUR PARTIELLE (PATCH) ──











# ── SUPPRIMER un équipement ──
@api_view(['DELETE'])
def equipement_delete(request, pk):
    try:
        equip = Equipement.objects.get(pk=pk)
    except Equipement.DoesNotExist:
        return Response({'error': 'Équipement non trouvé'}, status=status.HTTP_404_NOT_FOUND)

    equip.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)












# ── METTRE À JOUR le statut uniquement ──
