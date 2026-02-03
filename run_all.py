# run_all.py - Run all Python learning examples

import subprocess
import sys

def run_file(filename):
    """Run a Python file and display its output."""
    print(f"\n{'='*50}")
    print(f"Running {filename}")
    print('='*50)

    try:
        result = subprocess.run([sys.executable, filename],
                              capture_output=True, text=True, cwd='.')
        print(result.stdout)
        if result.stderr:
            print("Errors:", result.stderr)
    except Exception as e:
        print(f"Error running {filename}: {e}")

if __name__ == "__main__":
    files_to_run = [
        'basics.py',
        'control_flow.py',
        'functions.py',
        'data_structures.py',
        'classes.py',
        'file_io.py',
        'calculator.py',
        'modules.py'
    ]

    print("Python Learning Examples Runner")
    print("This will run all the example files in sequence.")

    for file in files_to_run:
        run_file(file)

    print(f"\n{'='*50}")
    print("All examples completed!")
    print("Now try running exercises.py to practice what you've learned.")
    print('='*50)