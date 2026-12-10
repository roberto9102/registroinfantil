# exceptions.py
from django.db.models.deletion import ProtectedError
from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status


def custom_exception_handler(exc, context):

    if isinstance(exc, ProtectedError):
        return Response(
            {
                "detail": "No puede eliminarse porque tiene registros relacionados."
            },
            status=status.HTTP_409_CONFLICT
        )

    return exception_handler(exc, context)