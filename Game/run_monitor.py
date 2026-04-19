import os
import subprocess
import sys

def run_monitor():
    print("--- AUREN REAL-TIME PLATFORM ---")
    print("Starting Flask-SocketIO server at http://localhost:5000")
    print("Please open your browser to visualize the simulation.")
    
    # Set PythonPath to include the root directory
    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    env = os.environ.copy()
    env["PYTHONPATH"] = project_root + os.pathsep + env.get("PYTHONPATH", "")

    # Run the server
    server_path = os.path.join(os.path.dirname(__file__), "monitor", "server.py")
    try:
        subprocess.run([sys.executable, server_path], env=env, check=True)
    except KeyboardInterrupt:
        print("\nMonitor stopped by user.")

if __name__ == "__main__":
    run_monitor()
