import json
import uuid
import os
from django.conf import settings
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.views import View
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import MathProblem, ChatSession, ChatMessage, ExportLog
from .serializers import (
    MathProblemSerializer, MathProblemCreateSerializer,
    SolveProblemRequestSerializer, SolveProblemResponseSerializer,
    ChatRequestSerializer, ChatResponseSerializer,
    ExportRequestSerializer, OCRRequestSerializer, OCRResponseSerializer
)
from .services import MathSolverService, OCRService, GraphService, ExportService

class SolveProblemView(APIView):
    """API view for solving math problems"""
    
    permission_classes = [AllowAny]
    
    def post(self, request):
        serializer = SolveProblemRequestSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            # Create or get session
            session_id = serializer.validated_data.get('session_id') or str(uuid.uuid4())
            
            # Create math problem
            problem_data = {
                'problem_text': serializer.validated_data.get('problem_text', ''),
                'problem_type': serializer.validated_data.get('problem_type', 'other'),
                'session_id': session_id
            }
            
            problem_serializer = MathProblemCreateSerializer(data=problem_data)
            if problem_serializer.is_valid():
                problem = problem_serializer.save()
            else:
                return Response(problem_serializer.errors, status=status.HTTP_400_BAD_REQUEST)
            
            # Solve the problem
            solver_service = MathSolverService()
            solution = solver_service.solve_problem(problem)
            
            # Update problem with solution
            problem.final_answer = solution.get('final_answer', '')
            problem.solution_steps = solution.get('steps', [])
            problem.graph_data = solution.get('graph_data', {})
            problem.save()
            
            # Prepare response
            response_data = {
                'success': True,
                'problem_id': problem.id,
                'solution': MathProblemSerializer(problem).data,
                'message': 'Problem solved successfully'
            }
            
            return Response(response_data, status=status.HTTP_200_OK)
            
        except Exception as e:
            return Response({
                'success': False,
                'message': f'Error solving problem: {str(e)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class OCRView(APIView):
    """API view for OCR processing of math problems"""
    
    permission_classes = [AllowAny]
    
    def post(self, request):
        serializer = OCRRequestSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            image = serializer.validated_data['image']
            session_id = serializer.validated_data.get('session_id') or str(uuid.uuid4())
            
            # Process OCR
            ocr_service = OCRService()
            result = ocr_service.extract_text_from_image(image)
            
            response_data = {
                'success': True,
                'extracted_text': result.get('text', ''),
                'confidence': result.get('confidence', 0.0),
                'message': 'Text extracted successfully'
            }
            
            return Response(response_data, status=status.HTTP_200_OK)
            
        except Exception as e:
            return Response({
                'success': False,
                'message': f'Error processing image: {str(e)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class ChatView(APIView):
    """API view for AI chat assistant"""
    
    permission_classes = [AllowAny]
    
    def post(self, request):
        serializer = ChatRequestSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            message = serializer.validated_data['message']
            session_id = serializer.validated_data.get('session_id') or str(uuid.uuid4())
            problem_id = serializer.validated_data.get('problem_id')
            
            # Get or create chat session
            chat_session, created = ChatSession.objects.get_or_create(
                session_id=session_id,
                defaults={'is_active': True}
            )
            
            # Add user message
            user_message = ChatMessage.objects.create(
                session=chat_session,
                message_type='user',
                content=message
            )
            
            # Generate AI response
            solver_service = MathSolverService()
            ai_response = solver_service.generate_chat_response(
                message, problem_id, chat_session
            )
            
            # Add AI message
            ai_message = ChatMessage.objects.create(
                session=chat_session,
                message_type='ai',
                content=ai_response
            )
            
            response_data = {
                'success': True,
                'message': {
                    'id': ai_message.id,
                    'message_type': ai_message.message_type,
                    'content': ai_message.content,
                    'timestamp': ai_message.timestamp
                },
                'session_id': session_id
            }
            
            return Response(response_data, status=status.HTTP_200_OK)
            
        except Exception as e:
            return Response({
                'success': False,
                'message': f'Error in chat: {str(e)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class ExportView(APIView):
    """API view for exporting solutions"""
    
    permission_classes = [AllowAny]
    
    def post(self, request):
        serializer = ExportRequestSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            problem_id = serializer.validated_data['problem_id']
            export_type = serializer.validated_data['export_type']
            session_id = serializer.validated_data.get('session_id', '')
            
            # Get problem
            try:
                problem = MathProblem.objects.get(id=problem_id)
            except MathProblem.DoesNotExist:
                return Response({
                    'success': False,
                    'message': 'Problem not found'
                }, status=status.HTTP_404_NOT_FOUND)
            
            # Generate export
            export_service = ExportService()
            export_data = export_service.export_solution(problem, export_type)
            
            # Log export
            ExportLog.objects.create(
                problem=problem,
                export_type=export_type,
                session_id=session_id
            )
            
            response_data = {
                'success': True,
                'export_data': export_data,
                'message': f'{export_type.upper()} export generated successfully'
            }
            
            return Response(response_data, status=status.HTTP_200_OK)
            
        except Exception as e:
            return Response({
                'success': False,
                'message': f'Error generating export: {str(e)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class GraphView(APIView):
    """API view for generating graph data"""
    
    permission_classes = [AllowAny]
    
    def post(self, request):
        try:
            equation = request.data.get('equation', '')
            graph_type = request.data.get('type', '2D')
            
            if not equation:
                return Response({
                    'success': False,
                    'message': 'Equation is required'
                }, status=status.HTTP_400_BAD_REQUEST)
            
            # Generate graph data
            graph_service = GraphService()
            graph_data = graph_service.generate_graph_data(equation, graph_type)
            
            response_data = {
                'success': True,
                'graph_data': graph_data,
                'message': 'Graph data generated successfully'
            }
            
            return Response(response_data, status=status.HTTP_200_OK)
            
        except Exception as e:
            return Response({
                'success': False,
                'message': f'Error generating graph: {str(e)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# Health check endpoint
@api_view(['GET'])
@permission_classes([AllowAny])
def health_check(request):
    """Health check endpoint"""
    return Response({
        'status': 'healthy',
        'message': 'Math Tutor API is running'
    }, status=status.HTTP_200_OK)

# Sample problems endpoint
@api_view(['GET'])
@permission_classes([AllowAny])
def sample_problems(request):
    """Get sample math problems"""
    
    sample_problems = [
        {
            'id': 1,
            'problem_text': 'Solve for x: 2x + 5 = 13',
            'problem_type': 'algebra',
            'difficulty': 'beginner'
        },
        {
            'id': 2,
            'problem_text': 'Find the derivative of x² + 3x + 2',
            'problem_type': 'calculus',
            'difficulty': 'intermediate'
        },
        {
            'id': 3,
            'problem_text': 'Calculate the area of a circle with radius 5',
            'problem_type': 'geometry',
            'difficulty': 'beginner'
        },
        {
            'id': 4,
            'problem_text': 'Simplify: (2x + 3)(x - 4)',
            'problem_type': 'algebra',
            'difficulty': 'intermediate'
        },
        {
            'id': 5,
            'problem_text': 'Solve: x² - 4x + 3 = 0',
            'problem_type': 'algebra',
            'difficulty': 'intermediate'
        }
    ]
    
    return Response({
        'success': True,
        'problems': sample_problems
    }, status=status.HTTP_200_OK)
