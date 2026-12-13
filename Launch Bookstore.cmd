@echo off
setlocal
pushd "%~dp0" || exit /b 1

if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" "main.py"
    goto finished
)

if exist "runtime\python\." set "PYTHONPATH=%CD%\runtime\python;%PYTHONPATH%"
where python.exe >nul 2>&1
if errorlevel 1 (
    py.exe -3 "main.py"
) else (
    python.exe "main.py"
)

:finished
set "bookstore_exit=%errorlevel%"
if not "%bookstore_exit%"=="0" (
    echo(
    echo Bookstore exited with error %bookstore_exit%. See CHANGES.md for setup.
    pause
)
popd
exit /b %bookstore_exit%
