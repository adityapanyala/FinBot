"""
FinBot Setup Script
Installs dependencies and sets up the development environment
"""

import subprocess
import sys
import os
from pathlib import Path


def run_command(command, cwd=None):
    """Run a command and check for errors"""
    try:
        result = subprocess.run(command, shell=True, check=True, cwd=cwd, capture_output=True, text=True)
        print(f"✅ {command}")
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"❌ {command}")
        print(f"Error: {e.stderr}")
        return None


def main():
    """Main setup function"""
    print("🚀 Setting up FinBot development environment...")
    
    # Get project root
    project_root = Path(__file__).parent.parent
    backend_dir = project_root / "backend"
    frontend_dir = project_root / "frontend"
    
    print(f"📁 Project root: {project_root}")
    
    # Install backend dependencies
    print("\n📦 Installing backend dependencies...")
    if backend_dir.exists():
        run_command("pip install -r requirements.txt", cwd=backend_dir)
    else:
        print("❌ Backend directory not found")
    
    # Install frontend dependencies
    print("\n📦 Installing frontend dependencies...")
    if frontend_dir.exists():
        run_command("npm install", cwd=frontend_dir)
    else:
        print("❌ Frontend directory not found")
    
    # Create data directories
    print("\n📁 Creating data directories...")
    data_dirs = [
        project_root / "data" / "chroma_db",
        project_root / "data" / "financial_documents",
        project_root / "data" / "sample_data",
        project_root / "data" / "embeddings"
    ]
    
    for dir_path in data_dirs:
        dir_path.mkdir(parents=True, exist_ok=True)
        print(f"✅ Created {dir_path}")
    
    # Check environment file
    env_file = project_root / ".env"
    if not env_file.exists():
        print("\n⚠️  .env file not found. Please copy .env.example to .env and configure your settings.")
    else:
        print("✅ .env file found")
    
    print("\n🎉 Setup complete!")
    print("\n📝 Next steps:")
    print("1. Configure your .env file with API keys")
    print("2. Install and start MongoDB")
    print("3. Run the backend: cd backend && uvicorn app.main:app --reload")
    print("4. Run the frontend: cd frontend && npm start")


if __name__ == "__main__":
    main()
