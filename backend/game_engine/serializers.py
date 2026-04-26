from rest_framework import serializers

class GuessInputSerializer(serializers.Serializer):
    letter = serializers.CharField(max_length=1)

    def validate_letter(self, value):
        if not value.isalpha():
            raise serializers.ValidationError("Must be a letter")
        return value.lower()