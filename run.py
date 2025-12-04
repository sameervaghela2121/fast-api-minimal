#!/usr/bin/env python3
"""Universal server runner script that detects environment from APP_ENV."""

import os
import sys
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

def load_environment():
    """Load environment based on APP_ENV variable."""
    # Get environment from APP_ENV or default to development
    app_env = os.getenv("APP_ENV", "development")
    
    print(f"🌍 Environment: {app_env}")
    
    # Load main .env file first (contains APP_ENV)
    main_env_file = project_root / ".env"
    if main_env_file.exists():
        from dotenv import load_dotenv
        load_dotenv(main_env_file)
        print(f"✅ Loaded main environment from {main_env_file}")
        
        # Update app_env in case it was set in .env file
        app_env = os.getenv("APP_ENV", app_env)
    
    # Load environment-specific .env file
    env_files = [
        project_root / f".env.{app_env}.local",
        project_root / f".env.{app_env}",
        project_root / ".env.local",
    ]
    
    for env_file in env_files:
        if env_file.exists():
            from dotenv import load_dotenv
            load_dotenv(env_file, override=True)
            print(f"✅ Loaded environment-specific config from {env_file}")
            break
    else:
        print(f"⚠️  No environment-specific file found for {app_env}")
    
    return app_env

def get_server_config(app_env: str):
    """Get server configuration based on environment."""
    configs = {
        "development": {
            "host": "0.0.0.0",
            "port": 3000,
            "reload": True,
            "log_level": "debug",
        },
        "staging": {
            "host": "0.0.0.0", 
            "port": 3000,
            "reload": False,
            "log_level": "info",
        },
        "production": {
            "host": "0.0.0.0",
            "port": 3000,
            "reload": False,
            "log_level": "warning",
        },
        "test": {
            "host": "127.0.0.1",
            "port": 3001,
            "reload": False,
            "log_level": "debug",
        }
    }
    
    return configs.get(app_env, configs["development"])

def main():
    """Run the server based on environment."""
    print("🚀 Starting FastAPI server...")
    
    # Load environment configuration
    app_env = load_environment()
    
    # Import uvicorn after setting environment
    try:
        import uvicorn
    except ImportError:
        print("❌ uvicorn not installed. Run: pip install -r requirements.txt")
        sys.exit(1)
    
    # Get server configuration
    config = get_server_config(app_env)
    
    print(f"🔧 Server config: {config}")
    
    # Run the server
    uvicorn.run(
        "app.main:app",
        **config,
        loop="uvloop"
    )

if __name__ == "__main__":
    main()
