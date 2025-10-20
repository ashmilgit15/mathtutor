from rest_framework import serializers
from .models import MathProblem, SolutionStep, ChatSession, ChatMessage, ExportLog

class SolutionStepSerializer(serializers.ModelSerializer):
    """Serializer for solution steps"""
    
    class Meta:
        model = SolutionStep
        fields = ['step_number', 'description', 'equation', 'explanation']

class MathProblemSerializer(serializers.ModelSerializer):
    """Serializer for math problems"""
    
    steps = SolutionStepSerializer(many=True, read_only=True)
    
    class Meta:
        model = MathProblem
        fields = [
            'id', 'problem_text', 'problem_type', 'difficulty', 
            'solution_steps', 'final_answer', 'graph_data', 
            'created_at', 'solved_by_ai', 'steps'
        ]
        read_only_fields = ['id', 'created_at', 'solved_by_ai']

class MathProblemCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating math problems"""
    
    class Meta:
        model = MathProblem
        fields = ['problem_text', 'problem_type', 'difficulty', 'image', 'session_id']
    
    def create(self, validated_data):
        # Set default values
        validated_data['final_answer'] = ''
        validated_data['solution_steps'] = []
        validated_data['graph_data'] = {}
        return super().create(validated_data)

class ChatMessageSerializer(serializers.ModelSerializer):
    """Serializer for chat messages"""
    
    class Meta:
        model = ChatMessage
        fields = ['id', 'message_type', 'content', 'timestamp']
        read_only_fields = ['id', 'timestamp']

class ChatSessionSerializer(serializers.ModelSerializer):
    """Serializer for chat sessions"""
    
    messages = ChatMessageSerializer(many=True, read_only=True)
    
    class Meta:
        model = ChatSession
        fields = ['id', 'session_id', 'problem', 'created_at', 'updated_at', 'is_active', 'messages']
        read_only_fields = ['id', 'created_at', 'updated_at']

class ExportLogSerializer(serializers.ModelSerializer):
    """Serializer for export logs"""
    
    class Meta:
        model = ExportLog
        fields = ['id', 'problem', 'export_type', 'exported_at', 'session_id']
        read_only_fields = ['id', 'exported_at']

# API Request/Response serializers
class SolveProblemRequestSerializer(serializers.Serializer):
    """Serializer for solve problem API request"""
    
    problem_text = serializers.CharField(required=False, allow_blank=True)
    problem_type = serializers.ChoiceField(choices=MathProblem.PROBLEM_TYPES, required=False)
    session_id = serializers.CharField(required=False, allow_blank=True)

class SolveProblemResponseSerializer(serializers.Serializer):
    """Serializer for solve problem API response"""
    
    success = serializers.BooleanField()
    problem_id = serializers.IntegerField()
    solution = MathProblemSerializer()
    message = serializers.CharField()

class ChatRequestSerializer(serializers.Serializer):
    """Serializer for chat API request"""
    
    message = serializers.CharField()
    session_id = serializers.CharField(required=False)
    problem_id = serializers.IntegerField(required=False)

class ChatResponseSerializer(serializers.Serializer):
    """Serializer for chat API response"""
    
    success = serializers.BooleanField()
    message = ChatMessageSerializer()
    session_id = serializers.CharField()

class GraphDataSerializer(serializers.Serializer):
    """Serializer for graph data"""
    
    type = serializers.ChoiceField(choices=['2D', '3D'])
    data = serializers.ListField()
    layout = serializers.DictField()

class ExportRequestSerializer(serializers.Serializer):
    """Serializer for export request"""
    
    problem_id = serializers.IntegerField()
    export_type = serializers.ChoiceField(choices=ExportLog.EXPORT_TYPES)
    session_id = serializers.CharField(required=False)

class OCRRequestSerializer(serializers.Serializer):
    """Serializer for OCR request"""
    
    image = serializers.ImageField()
    session_id = serializers.CharField(required=False)

class OCRResponseSerializer(serializers.Serializer):
    """Serializer for OCR response"""
    
    success = serializers.BooleanField()
    extracted_text = serializers.CharField()
    confidence = serializers.FloatField()
    message = serializers.CharField()

