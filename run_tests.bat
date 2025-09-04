@echo off
echo ============================================================
echo    COMPLETE TEST EXECUTION WITH AUTOMATIC REPORT OPENING
echo ============================================================
echo.

echo Step 1: Running tests and generating report...
call execute_and_create_report.bat

echo.
echo Step 2: Opening Allure report automatically...
call open_report.bat
