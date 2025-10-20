# Math Tutor - AI-Powered Mathematics Learning Platform

A comprehensive, modern math learning platform that combines AI-powered problem solving, interactive graphs, OCR recognition, and personalized tutoring to help students master mathematics from basic arithmetic to advanced calculus.

![Math Tutor](https://img.shields.io/badge/Math%20Tutor-AI%20Powered-blue)
![React](https://img.shields.io/badge/React-19.2.0-blue)
![Django](https://img.shields.io/badge/Django-5.2.7-green)
![Tailwind CSS](https://img.shields.io/badge/Tailwind%20CSS-4.1.14-blue)
![License](https://img.shields.io/badge/License-MIT-green)

## 🌟 Features

### 🧮 Comprehensive Math Solving
- **Step-by-step solutions** for all math topics
- **AI-powered problem analysis** and solution generation
- **Multiple problem types**: Algebra, Calculus, Geometry, Statistics, Trigonometry
- **Auto-detection** of problem types and difficulty levels

### 📱 Modern User Interface
- **Responsive design** for mobile, tablet, and desktop
- **Interactive components** with smooth animations
- **Dark/light mode** support
- **Accessible** and user-friendly interface

### 🔍 OCR Recognition
- **Handwritten math problem** recognition
- **Image upload** support for photos of math problems
- **High accuracy** text extraction and processing

### 📊 Interactive Graphing
- **2D and 3D graph plotting** with Plotly.js
- **Real-time visualization** of mathematical functions
- **Interactive zoom, pan, and rotation**
- **Multiple graph types**: Linear, Quadratic, Trigonometric, etc.

### 🤖 AI Chat Assistant
- **Personalized tutoring** with conversational AI
- **Step-by-step guidance** and hints
- **Context-aware responses** based on current problem
- **Learning path recommendations**

### 📤 Export & Download
- **PDF export** with complete solutions and graphs
- **Text file** export for offline reference
- **Graph image** downloads
- **LaTeX format** for academic use
- **Copy to clipboard** functionality

### 🔒 Privacy & Security
- **No user registration** required
- **Local processing** when possible
- **Secure API endpoints**
- **GDPR compliant** data handling

## 🚀 Quick Start

### Prerequisites
- Node.js 16+ and npm
- Python 3.8+
- Git

### Frontend Setup (React)

```bash
# Navigate to frontend directory
cd math-tutor-frontend

# Install dependencies
npm install

# Start development server
npm start
```

The frontend will be available at `http://localhost:3000`

### Backend Setup (Django)

```bash
# Navigate to backend directory
cd math_tutor_backend

# Create virtual environment
python -m venv math_tutor_env
source math_tutor_env/bin/activate  # On Windows: math_tutor_env\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser (optional)
python manage.py createsuperuser

# Start development server
python manage.py runserver
```

The backend API will be available at `http://localhost:8000`

## 🛠️ Technology Stack

### Frontend
- **React 19.2.0** - Modern UI library
- **Tailwind CSS 4.1.14** - Utility-first CSS framework
- **React Router 7.9.4** - Client-side routing
- **Plotly.js 3.1.1** - Interactive graphs
- **Axios 1.12.2** - HTTP client
- **Chart.js 4.5.1** - Additional charting

### Backend
- **Django 5.2.7** - Web framework
- **Django REST Framework 3.16.1** - API framework
- **SQLite** - Database (easily configurable for PostgreSQL)
- **OpenAI API** - AI problem solving
- **SymPy** - Symbolic mathematics
- **NumPy** - Numerical computing
- **Matplotlib/Plotly** - Graph generation

### AI & ML
- **OpenAI GPT-3.5/GPT-4** - Natural language processing
- **SymPy** - Symbolic math computation
- **Tesseract OCR** - Handwritten text recognition
- **Wolfram Alpha API** - Advanced math computation

## 📁 Project Structure

```
math-tutor/
├── math-tutor-frontend/          # React frontend
│   ├── src/
│   │   ├── components/          # Reusable components
│   │   │   ├── Navbar.js
│   │   │   ├── Footer.js
│   │   │   ├── MathSolverInterface.js
│   │   │   ├── GraphPanel.js
│   │   │   ├── AIAssistant.js
│   │   │   └── ExportPanel.js
│   │   ├── pages/               # Page components
│   │   │   ├── Home.js
│   │   │   ├── Solver.js
│   │   │   ├── About.js
│   │   │   └── Contact.js
│   │   ├── utils/               # Utility functions
│   │   └── assets/              # Static assets
│   ├── public/                  # Public files
│   └── package.json
├── math_tutor_backend/          # Django backend
│   ├── solver/                  # Main app
│   │   ├── models.py           # Database models
│   │   ├── views.py            # API views
│   │   ├── serializers.py      # API serializers
│   │   ├── services.py         # Business logic
│   │   ├── urls.py             # URL routing
│   │   └── admin.py            # Admin interface
│   ├── math_tutor_backend/     # Project settings
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   ├── media/                  # User uploads
│   ├── static/                 # Static files
│   └── requirements.txt
└── README.md
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the backend directory:

```env
# API Keys
OPENAI_API_KEY=your_openai_api_key_here
WOLFRAM_APP_ID=your_wolfram_app_id_here

# Django Settings
SECRET_KEY=your_secret_key_here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Database (optional - defaults to SQLite)
DATABASE_URL=postgresql://user:password@localhost/math_tutor

# CORS Settings
CORS_ALLOWED_ORIGINS=http://localhost:3000,https://your-domain.com
```

### API Configuration

The backend provides the following API endpoints:

- `POST /api/solve/` - Solve math problems
- `POST /api/ocr/` - Process handwritten problems
- `POST /api/chat/` - AI chat assistant
- `POST /api/export/` - Export solutions
- `POST /api/graph/` - Generate graph data
- `GET /api/health/` - Health check
- `GET /api/sample-problems/` - Get sample problems

## 🚀 Deployment

### Frontend (Vercel)

1. Connect your GitHub repository to Vercel
2. Set build command: `npm run build`
3. Set output directory: `build`
4. Deploy!

### Backend (Railway/Heroku/DigitalOcean)

1. Create a new app on your platform
2. Connect your repository
3. Set environment variables
4. Deploy!

### Full Stack (Docker)

```bash
# Build and run with Docker Compose
docker-compose up --build
```

## 🧪 Testing

### Frontend Testing
```bash
cd math-tutor-frontend
npm test
```

### Backend Testing
```bash
cd math_tutor_backend
python manage.py test
```

## 📊 Sample Data

The application includes comprehensive sample data:

- **Sample Problems**: 20+ math problems across all topics
- **Mock Solutions**: Step-by-step solutions for testing
- **Graph Examples**: Various function types and visualizations
- **Chat Responses**: AI assistant responses for common questions

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guidelines](CONTRIBUTING.md) for details.

### Development Setup

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **OpenAI** for GPT API
- **SymPy** for symbolic mathematics
- **Plotly** for interactive graphs
- **Tailwind CSS** for styling
- **Django** and **React** communities

## 📞 Support

- **Documentation**: [Wiki](https://github.com/your-repo/wiki)
- **Issues**: [GitHub Issues](https://github.com/your-repo/issues)
- **Discussions**: [GitHub Discussions](https://github.com/your-repo/discussions)

## 🔮 Roadmap

- [ ] User authentication and progress tracking
- [ ] Advanced calculus and linear algebra support
- [ ] Mobile app (React Native)
- [ ] Collaborative problem solving
- [ ] Integration with learning management systems
- [ ] Advanced analytics and progress reports

---

**Made with ❤️ by the Math Tutor Team**

*Empowering students worldwide to master mathematics through AI-powered learning.*