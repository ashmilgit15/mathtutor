#!/bin/bash

# Math Tutor Setup Script
# This script sets up the complete Math Tutor application

set -e

echo "🚀 Setting up Math Tutor - AI-Powered Mathematics Learning Platform"
echo "=================================================================="

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Check if required tools are installed
check_requirements() {
    print_status "Checking system requirements..."
    
    # Check Node.js
    if ! command -v node &> /dev/null; then
        print_error "Node.js is not installed. Please install Node.js 16+ from https://nodejs.org/"
        exit 1
    fi
    
    # Check Python
    if ! command -v python3 &> /dev/null; then
        print_error "Python 3 is not installed. Please install Python 3.8+ from https://python.org/"
        exit 1
    fi
    
    # Check pip
    if ! command -v pip3 &> /dev/null; then
        print_error "pip3 is not installed. Please install pip3."
        exit 1
    fi
    
    print_success "All requirements are met!"
}

# Setup Frontend
setup_frontend() {
    print_status "Setting up React frontend..."
    
    cd math-tutor-frontend
    
    # Install dependencies
    print_status "Installing frontend dependencies..."
    npm install
    
    print_success "Frontend setup completed!"
    cd ..
}

# Setup Backend
setup_backend() {
    print_status "Setting up Django backend..."
    
    cd math_tutor_backend
    
    # Create virtual environment
    print_status "Creating Python virtual environment..."
    python3 -m venv math_tutor_env
    
    # Activate virtual environment
    print_status "Activating virtual environment..."
    source math_tutor_env/bin/activate
    
    # Install dependencies
    print_status "Installing backend dependencies..."
    pip install -r requirements.txt
    
    # Create environment file
    if [ ! -f .env ]; then
        print_status "Creating environment file..."
        cp env.example .env
        print_warning "Please edit .env file with your API keys and configuration!"
    fi
    
    # Run migrations
    print_status "Running database migrations..."
    python manage.py makemigrations
    python manage.py migrate
    
    # Create superuser (optional)
    print_status "Creating superuser for admin access..."
    echo "from django.contrib.auth import get_user_model; User = get_user_model(); User.objects.create_superuser('admin', 'admin@example.com', 'admin123')" | python manage.py shell
    
    print_success "Backend setup completed!"
    cd ..
}

# Create sample data
create_sample_data() {
    print_status "Creating sample data..."
    
    cd math_tutor_backend
    source math_tutor_env/bin/activate
    
    # Create sample math problems
    python manage.py shell << EOF
from solver.models import MathProblem

# Sample problems
sample_problems = [
    {
        'problem_text': 'Solve for x: 2x + 5 = 13',
        'problem_type': 'algebra',
        'difficulty': 'beginner',
        'final_answer': 'x = 4',
        'solution_steps': [
            {'step': 1, 'description': 'Subtract 5 from both sides', 'equation': '2x + 5 - 5 = 13 - 5', 'explanation': 'Isolating the term with x'},
            {'step': 2, 'description': 'Simplify', 'equation': '2x = 8', 'explanation': '2x = 13 - 5 = 8'},
            {'step': 3, 'description': 'Divide by 2', 'equation': 'x = 4', 'explanation': 'x = 8 ÷ 2 = 4'}
        ]
    },
    {
        'problem_text': 'Find the derivative of x² + 3x + 2',
        'problem_type': 'calculus',
        'difficulty': 'intermediate',
        'final_answer': '2x + 3',
        'solution_steps': [
            {'step': 1, 'description': 'Apply power rule to x²', 'equation': 'd/dx(x²) = 2x', 'explanation': 'Power rule: d/dx(x^n) = nx^(n-1)'},
            {'step': 2, 'description': 'Apply power rule to 3x', 'equation': 'd/dx(3x) = 3', 'explanation': 'd/dx(3x) = 3 × d/dx(x) = 3 × 1 = 3'},
            {'step': 3, 'description': 'Derivative of constant', 'equation': 'd/dx(2) = 0', 'explanation': 'Derivative of any constant is 0'},
            {'step': 4, 'description': 'Combine results', 'equation': 'd/dx(x² + 3x + 2) = 2x + 3', 'explanation': 'Sum rule: d/dx(f + g) = f\' + g\''}
        ]
    },
    {
        'problem_text': 'Calculate the area of a circle with radius 5',
        'problem_type': 'geometry',
        'difficulty': 'beginner',
        'final_answer': '25π or approximately 78.54',
        'solution_steps': [
            {'step': 1, 'description': 'Identify the formula', 'equation': 'A = πr²', 'explanation': 'Area of circle formula'},
            {'step': 2, 'description': 'Substitute radius', 'equation': 'A = π(5)²', 'explanation': 'r = 5'},
            {'step': 3, 'description': 'Calculate', 'equation': 'A = π × 25 = 25π', 'explanation': '5² = 25'},
            {'step': 4, 'description': 'Approximate value', 'equation': 'A ≈ 78.54', 'explanation': 'π ≈ 3.14159'}
        ]
    }
]

for problem_data in sample_problems:
    problem = MathProblem.objects.create(**problem_data)
    print(f"Created problem: {problem.problem_text[:50]}...")

print("Sample data created successfully!")
EOF
    
    print_success "Sample data created!"
    cd ..
}

# Main setup function
main() {
    echo
    print_status "Starting Math Tutor setup..."
    echo
    
    # Check requirements
    check_requirements
    
    # Setup frontend
    setup_frontend
    
    # Setup backend
    setup_backend
    
    # Create sample data
    create_sample_data
    
    echo
    print_success "🎉 Math Tutor setup completed successfully!"
    echo
    echo "📋 Next steps:"
    echo "1. Edit math_tutor_backend/.env with your API keys"
    echo "2. Start the backend: cd math_tutor_backend && source math_tutor_env/bin/activate && python manage.py runserver"
    echo "3. Start the frontend: cd math-tutor-frontend && npm start"
    echo
    echo "🌐 Access the application:"
    echo "- Frontend: http://localhost:3000"
    echo "- Backend API: http://localhost:8000"
    echo "- Admin Panel: http://localhost:8000/admin (admin/admin123)"
    echo
    print_status "Happy learning! 📚"
}

# Run main function
main "$@"