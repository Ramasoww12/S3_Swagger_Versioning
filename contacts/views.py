
from drf_spectacular.utils import extend_schema, extend_schema_view
from rest_framework import viewsets
from rest_framework.permissions import AllowAny

from .models import Contact
from .serializers import ContactSerializerV1, ContactSerializerV2


@extend_schema_view(
    list=extend_schema(
        summary="Lister les contacts",
        description="Récupère la liste de tous les contacts.",
        tags=["Gestion des contacts"],
    ),
    retrieve=extend_schema(
        summary="Consulter un contact",
        description="Récupère les informations d'un contact.",
        tags=["Gestion des contacts"],
    ),
    create=extend_schema(
        summary="Créer un contact",
        description="Enregistre un nouveau contact.",
        tags=["Gestion des contacts"],
    ),
    update=extend_schema(
        summary="Modifier un contact",
        description="Remplace les informations d'un contact.",
        tags=["Gestion des contacts"],
    ),
    partial_update=extend_schema(
        summary="Modifier partiellement un contact",
        description="Modifie uniquement les champs transmis.",
        tags=["Gestion des contacts"],
    ),
    destroy=extend_schema(
        summary="Supprimer un contact",
        description="Supprime un contact.",
        tags=["Gestion des contacts"],
    ),
)
class ContactViewSet(viewsets.ModelViewSet):
    queryset = Contact.objects.all().order_by('-date_creation')
    permission_classes = [AllowAny]

    def get_serializer_class(self):
        if self.request.version == 'v1':
            return ContactSerializerV1
        return ContactSerializerV2
