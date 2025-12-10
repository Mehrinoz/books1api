from rest_framework import serializers

from .models import Topic, QuizQuestion


class QuizQuestionSerializer(serializers.ModelSerializer):
    a = serializers.SerializerMethodField()
    b = serializers.SerializerMethodField()
    c = serializers.SerializerMethodField()
    d = serializers.SerializerMethodField()

    class Meta:
        model = QuizQuestion
        fields = ["question", "a", "b", "c", "d"]

    def get_a(self, obj):
        return {"text": obj.option_a, "isTrue": str(obj.correct_option == 'a').lower()}

    def get_b(self, obj):
        return {"text": obj.option_b, "isTrue": str(obj.correct_option == 'b').lower()}

    def get_c(self, obj):
        return {"text": obj.option_c, "isTrue": str(obj.correct_option == 'c').lower()}

    def get_d(self, obj):
        return {"text": obj.option_d, "isTrue": str(obj.correct_option == 'd').lower()}


class TopicSerializer(serializers.ModelSerializer):
    questions = QuizQuestionSerializer(many=True, read_only=True)

    class Meta:
        model = Topic
        fields = ["id", "title", "pdf", "quiz_file", "status", "questions"]


class TopicStatusSerializer(serializers.ModelSerializer):
    """Serializer used faqat status ni o'zgartirish uchun."""

    class Meta:
        model = Topic
        fields = ["status"]

