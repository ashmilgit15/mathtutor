from django.db import models
from django.contrib.auth.models import User
import json

class MathProblem(models.Model):
    """Model to store math problems and their solutions"""
    
    PROBLEM_TYPES = [
        ('algebra', 'Algebra'),
        ('calculus', 'Calculus'),
        ('geometry', 'Geometry'),
        ('statistics', 'Statistics'),
        ('trigonometry', 'Trigonometry'),
        ('linear_algebra', 'Linear Algebra'),
        ('differential_equations', 'Differential Equations'),
        ('probability', 'Probability'),
        ('number_theory', 'Number Theory'),
        ('other', 'Other'),
    ]
    
    DIFFICULTY_LEVELS = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
        ('expert', 'Expert'),
    ]
    
    problem_text = models.TextField()
    problem_type = models.CharField(max_length=50, choices=PROBLEM_TYPES, default='other')
    difficulty = models.CharField(max_length=20, choices=DIFFICULTY_LEVELS, default='beginner')
    image = models.ImageField(upload_to='math_problems/', null=True, blank=True)
    
    # Solution data
    solution_steps = models.JSONField(default=list)
    final_answer = models.TextField()
    graph_data = models.JSONField(default=dict, null=True, blank=True)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    solved_by_ai = models.BooleanField(default=True)
    
    # User session (optional, for analytics)
    session_id = models.CharField(max_length=100, null=True, blank=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.problem_type.title()} - {self.problem_text[:50]}..."
    
    def get_solution_steps(self):
        """Return solution steps as a list"""
        if isinstance(self.solution_steps, str):
            return json.loads(self.solution_steps)
        return self.solution_steps or []
    
    def set_solution_steps(self, steps):
        """Set solution steps"""
        self.solution_steps = steps

class SolutionStep(models.Model):
    """Model for individual solution steps"""
    
    problem = models.ForeignKey(MathProblem, on_delete=models.CASCADE, related_name='steps')
    step_number = models.PositiveIntegerField()
    description = models.TextField()
    equation = models.TextField(null=True, blank=True)
    explanation = models.TextField()
    
    class Meta:
        ordering = ['step_number']
        unique_together = ['problem', 'step_number']
    
    def __str__(self):
        return f"Step {self.step_number}: {self.description}"

class ChatSession(models.Model):
    """Model for AI chat sessions"""
    
    session_id = models.CharField(max_length=100, unique=True)
    problem = models.ForeignKey(MathProblem, on_delete=models.CASCADE, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-updated_at']
    
    def __str__(self):
        return f"Chat Session {self.session_id}"

class ChatMessage(models.Model):
    """Model for chat messages in AI assistant"""
    
    MESSAGE_TYPES = [
        ('user', 'User'),
        ('ai', 'AI Assistant'),
        ('system', 'System'),
    ]
    
    session = models.ForeignKey(ChatSession, on_delete=models.CASCADE, related_name='messages')
    message_type = models.CharField(max_length=10, choices=MESSAGE_TYPES)
    content = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['timestamp']
    
    def __str__(self):
        return f"{self.message_type}: {self.content[:50]}..."

class ExportLog(models.Model):
    """Model to track exports for analytics"""
    
    EXPORT_TYPES = [
        ('pdf', 'PDF'),
        ('text', 'Text'),
        ('image', 'Image'),
        ('latex', 'LaTeX'),
    ]
    
    problem = models.ForeignKey(MathProblem, on_delete=models.CASCADE)
    export_type = models.CharField(max_length=10, choices=EXPORT_TYPES)
    exported_at = models.DateTimeField(auto_now_add=True)
    session_id = models.CharField(max_length=100, null=True, blank=True)
    
    class Meta:
        ordering = ['-exported_at']
    
    def __str__(self):
        return f"{self.export_type.upper()} export for Problem {self.problem.id}"
