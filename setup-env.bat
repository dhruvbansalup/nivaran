@echo off
if not exist "backend\.env" (
    echo Creating backend\.env...
    echo. > backend\.env
)
if not exist "ai_layer\.env" (
    echo Creating ai_layer\.env...
    echo. > ai_layer\.env
)
if not exist "web\.env" (
    echo Creating web\.env...
    echo. > web\.env
)
echo Environment files are ready!