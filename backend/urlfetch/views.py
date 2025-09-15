from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.conf import settings
from django.http import JsonResponse
from urllib.parse import urljoin
import os
from .serializers import *
from .utils import fetch_metadata, download_file, convert_file


class FetchMetadataView(APIView):

    def post(self, request):
        serializer = MetadataRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        url = serializer.validated_data["url"]

        try:
            metadata = fetch_metadata(url)
            response_serializer = MetadataResponseSerializer(metadata)
            return Response(response_serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)


class DownloadView(APIView):

    def post(self, request):
        serializer = DownloadRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        url = serializer.validated_data["url"]
        format_id = serializer.validated_data["format_id"]
        extension = serializer.validated_data["extension"]

        try:
            file_path = download_file(url, format_id, extension)

            relative_path = os.path.relpath(file_path, settings.MEDIA_ROOT)
            file_url = urljoin(settings.MEDIA_URL, relative_path)

            response_serializer = DownloadResponseSerializer({"file_url": file_url})
            return Response(response_serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
