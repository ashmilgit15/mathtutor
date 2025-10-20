@echo off
echo Starting Math Tutor Application...
echo.

echo Starting Django Backend Server...
start "Django Backend" cmd /k "cd /d C:\Users\"Ashmil P"\Desktop\maths\math_tutor_backend && C:\Users\"Ashmil P"\Desktop\maths\math_tutor_env\Scripts\activate && python manage.py runserver"

echo Waiting 3 seconds for backend to start...
timeout /t 3 /nobreak > nul

echo Starting React Frontend Server...
start "React Frontend" cmd /k "cd /d C:\Users\"Ashmil P"\Desktop\maths\math-tutor-frontend && npm start"

echo.
echo Both servers are starting...
echo.
echo Backend API: http://127.0.0.1:8000/api/
echo Frontend App: http://localhost:3000/
echo.
echo Press any key to exit this window...
pause > nul





