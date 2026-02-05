# Create a virtual environment
python -m venv venv

# Activate the virtual environment
.\venv\Scripts\Activate.ps1

# Upgrade pip
python -m pip install --upgrade pip

# Install the required packages
pip install -r requirements.txt

# Install development dependencies
pip install -r requirements-dev.txt

# Install NLTK data
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('wordnet')"

# Create a .gitignore file
@"
# Python
__pycache__/
*.py[cod]
*`$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual Environment
venv/
ENV/

# IDE
.vscode/
.idea/

# Logs and databases
*.log
*.sqlite
*.db
*.sqlite3

# Environment variables
.env

# Jupyter Notebook
.ipynb_checkpoints

# OS generated files
.DS_Store
.DS_Store?
._*
.Spotlight-V100
.Trashes
ehthumbs.db
Thumbs.db
"@ | Out-File -FilePath ".gitignore" -Encoding utf8

Write-Host "`nSetup complete! You can now run the application using:"
Write-Host "1. For the main dashboard: python main.py"
Write-Host "2. For the Streamlit dashboard: streamlit run simple_streamlit_dashboard.py"
Write-Host "3. Or use VS Code's debugger with the provided launch configurations"
Write-Host "`nAccess the dashboards at:"
Write-Host "- Main Dashboard: http://localhost:8050"
Write-Host "- Streamlit Dashboard: http://localhost:8501"
