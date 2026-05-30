@echo off
echo ===================================================
echo 🚀 STARTING LUANAR LEARNHUB SYSTEM ARCHITECTURE...
echo ===================================================

:: 1. Launch Content Service on Port 8000
echo 📄 Starting Content Microservice on Port 8000...
start "Content Service" cmd /k ".\env\Scripts\python.exe .\Content_service\manage.py runserver 8000"

:: 2. Launch Attendance Service on Port 8001
echo ⏱️ Starting Attendance Microservice on Port 8001...
start "Attendance Service" cmd /k ".\env\Scripts\python.exe .\attendance_service\manage.py runserver 8001"

:: 3. Launch Quiz Service on Port 8002
echo ❓ Starting Quiz Microservice on Port 8002...
start "Quiz Service" cmd /k ".\env\Scripts\python.exe .\quiz_service\manage.py runserver 8002"

:: 4. Launch User Profile Service on Port 8003
echo 🔑 Starting User Auth Microservice on Port 8003...
start "User Service" cmd /k ".\env\Scripts\python.exe .\user_service\manage.py runserver 8003"

:: 5. Launch Frontend Local Server on Port 3000
echo 🌐 Starting Frontend Server on Port 3000...
start "Frontend Viewer" cmd /k ".\env\Scripts\python.exe -m http.server 3000"

echo ===================================================
echo 🎉 ALL MICROSERVICES LIVE! CHECK PORTAL AT:
echo 👉 http://localhost:3000/frontend/index.html
echo ===================================================
pause
