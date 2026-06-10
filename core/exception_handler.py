from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status
import logging

logger = logging.getLogger(__name__)


def custom_exception_handler(exc, context):
    # Log error
    logger.exception(exc)

    # DRF এর default error handle
    response = exception_handler(exc, context)

    # ValidationError, NotFound, PermissionDenied ইত্যাদি
    if response is not None:
        return Response(
            {
                "success": False,
                "errors": response.data
            },
            status=response.status_code
        )

    # Unhandled error
    return Response(
        {
            "success": False,
            "message": "Internal Server Error"
        },
        status=status.HTTP_500_INTERNAL_SERVER_ERROR
    )