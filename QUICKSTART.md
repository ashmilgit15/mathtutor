# Math Tutor - Quick Start Guide

## 🚀 Quick Start (5 Minutes)

### Prerequisites
- Node.js 16+ ([Download](https://nodejs.org/))
- Python 3.8+ ([Download](https://python.org/))
- Git ([Download](https://git-scm.com/))

### 1. Clone and Setup

```bash
# Clone the repository
git clone https://github.com/your-repo/math-tutor.git
cd math-tutor

# Setup frontend
cd math-tutor-frontend
npm install
npm start

# In a new terminal, setup backend
cd ../math_tutor_backend
python -m venv math_tutor_env
math_tutor_env\Scripts\activate  # Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

### 2. Access the Application

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **Admin Panel**: http://localhost:8000/admin

### 3. Configure API Keys (Optional)

Edit `math_tutor_backend/.env`:
```env
OPENAI_API_KEY=your-openai-api-key
WOLFRAM_APP_ID=your-wolfram-app-id
```

## 🎯 Features to Try

1. **Solve Math Problems**: Type "Solve for x: 2x + 5 = 13"
2. **Upload Handwritten**: Take a photo of a math problem
3. **Interactive Graphs**: Try plotting "y = x² - 4"
4. **AI Chat**: Ask "Can you explain this step?"
5. **Export Solutions**: Download as PDF or copy text

## 🐳 Docker Quick Start

```bash
docker-compose up --build
```

## 📱 Mobile Testing

The app is fully responsive! Test on mobile devices or use browser dev tools.

## 🔧 Troubleshooting

### Common Issues

1. **Port already in use**: Change ports in package.json and settings.py
2. **Python dependencies**: Ensure virtual environment is activated
3. **Node modules**: Delete node_modules and run `npm install` again

### Need Help?

- Check the [full README](README.md)
- Open an [issue](https://github.com/your-repo/issues)
- Join our [discussions](https://github.com/your-repo/discussions)

---

**Ready to start learning math with AI? Let's go! 🎓**





