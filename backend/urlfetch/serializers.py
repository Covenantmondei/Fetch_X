from rest_framework import serializers


class MetadataRequestSerializer(serializers.Serializer):
    url = serializers.URLField()


class FormatSerializer(serializers.Serializer):
    format_id = serializers.CharField()
    extension = serializers.CharField()
    type = serializers.CharField()
    resolution = serializers.CharField(allow_null=True, required=False)
    abr = serializers.IntegerField(allow_null=True, required=False)
    filesize_mb = serializers.FloatField()


class MetadataResponseSerializer(serializers.Serializer):
    title = serializers.CharField()
    thumbnail = serializers.URLField(allow_null=True)
    formats = FormatSerializer(many=True)


class DownloadRequestSerializer(serializers.Serializer):
    url = serializers.URLField()
    format_id = serializers.CharField()
    extension = serializers.CharField()


class DownloadResponseSerializer(serializers.Serializer):
    file_url = serializers.CharField()
