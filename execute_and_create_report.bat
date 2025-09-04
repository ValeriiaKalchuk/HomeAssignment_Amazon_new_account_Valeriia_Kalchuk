@echo off
echo ============================================================
echo    AMAZON ACCOUNT REGISTRATION TEST SUITE
echo ============================================================
echo.

echo Installing/Updating Python dependencies...
pip install -r requirements.txt

echo.
echo Running tests with Allure reporting...
pytest --alluredir=allure-results --clean-alluredir -v

echo.
echo Generating Allure report...
npx allure generate allure-results --clean -o allure-report

echo.
echo ============================================================
echo Test execution completed!
echo ============================================================
echo.
echo Starting Allure report server...
echo The report will open in your browser automatically.
echo Press Ctrl+C in this window to stop the server when done.
