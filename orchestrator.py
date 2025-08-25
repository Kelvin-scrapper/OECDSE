import os
import subprocess

def run_script(script_name):
    """Runs a python script and prints its output."""
    print(f"--- Running {script_name} ---")
    try:
        result = subprocess.run(['python', script_name], check=True, capture_output=True, text=True)
        print(result.stdout)
        print(result.stderr)
    except subprocess.CalledProcessError as e:
        print(f"Error running {script_name}:")
        print(e.stdout)
        print(e.stderr)
    print(f"--- Finished {script_name} ---")

if __name__ == "__main__":
    run_script('main.py')
    run_script('map.py')
