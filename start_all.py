"""
FraudShield Full-Stack Orchestrator
Starts Core Logic, API Gateway, and Streamlit Dashboard simultaneously.
"""
import subprocess
import time
import sys
import os

def start_all():
    print("="*50)
    print("STARTING FRAUDSHIELD FULL-STACK ECOSYSTEM")
    print("="*50)

    processes = []
    
    try:
        # 1. Start Core Service (@ :8001)
        print("\n[1/3] Launching Core Engine...")
        core = subprocess.Popen([sys.executable, "-m", "core.service"], 
                               stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        processes.append(core)
        time.sleep(3)
        print("Core Engine logic is live on port 8001.")

        # 2. Start API Gateway (@ :8000)
        print("\n[2/3] Launching API Gateway...")
        gateway = subprocess.Popen([sys.executable, "api_gateway.py"],
                                  stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        processes.append(gateway)
        time.sleep(2)
        print("API Gateway (Modular Proxy) is live on port 8000.")

        # 3. Start Streamlit Dashboard (@ :8501)
        print("\n[3/3] Launching Analyst Dashboard...")
        # Use shell=True for 'streamlit' command on Windows
        dashboard = subprocess.Popen(["streamlit", "run", "dashboard/app.py", "--server.port", "8501"],
                                    shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        processes.append(dashboard)
        time.sleep(5)
        print("Streamlit UI is live on port 8501.")

        print("\n" + "="*50)
        print("ALL SYSTEMS OPERATIONAL")
        print("="*50)
        print("\nDashboard URL: http://localhost:8501")
        print("API Docs:      http://localhost:8000/docs")
        print("\nPress CTRL+C to stop all services.")

        # Stay alive and check for process health
        while True:
            for p in processes:
                if p.poll() is not None:
                    print(f"CRITICAL: Process {p.args} stopped with code {p.returncode}")
                    # Try to capture error
                    out, err = p.communicate()
                    print(f"Error: {err}")
                    return
            time.sleep(2)
            
    except KeyboardInterrupt:
        print("\nShutting down FraudShield ecosystem...")
        for p in processes:
            p.terminate()
        print("All services stopped.")
        sys.exit(0)

if __name__ == "__main__":
    start_all()
