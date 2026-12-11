
from rest_framework import serializers

from .models import Contact


class ContactSerializerV1(serializers.ModelSerializer):
    """Serializer de la première version de l'API."""

    class Meta:
        model = Contact
        fields = [
            'id',
            'nom',
            'prenom',
            'email',
            'telephone',
        ]
        read_only_fields = ['id']


class ContactSerializerV2(serializers.ModelSerializer):
    """Serializer de la deuxième version de l'API."""

    class Meta:
        model = Contact
        fields = [
            'id',
            'nom',
            'prenom',
            'email',
            'telephone',
            'entreprise',
            'date_creation',
        ]
        read_only_fields = ['id', 'date_creation']
