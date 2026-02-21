import subprocess
import time
import sys
import os
import signal

services = {
    "core": ["python", "core/issuer.py"],
    "flow": ["python", "flow/ingestor.py"],
    "bridge": ["python", "bridge/enforcer.py"]
}

processes = {}

def start_services():
    for name, cmd in services.items():
        print(f"Starting {name}...")
        processes[name] = subprocess.Popen(cmd)
    
    print("Waiting 5 seconds for initialization...")
    time.sleep(5)

def stop_services():
    print("\nStopping services...")
    for name, proc in processes.items():
        print(f"Killing {name}...")
        proc.terminate()
        proc.wait()

if __name__ == "__main__":
    try:
        start_services()
        print("Stack is running. Press Ctrl+C to stop.")
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        stop_services()
    except Exception as e:
        print(f"Error: {e}")
        stop_services()
