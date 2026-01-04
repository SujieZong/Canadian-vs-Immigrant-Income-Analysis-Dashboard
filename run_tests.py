#!/usr/bin/env python3
"""
Test runner script for the Canadian vs Immigrant Income Analysis project.

This script runs all tests and provides a summary of results.
"""

import sys
import os
import subprocess

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def run_tests():
    """Run the test suite and report results."""
    print("=" * 60)
    print("Canadian vs Immigrant Income Analysis - Test Suite")
    print("=" * 60)
    
    try:
        # Run pytest
        result = subprocess.run([
            'python', '-m', 'pytest', 'tests/', '-v', '--tb=short'
        ], cwd=os.path.dirname(__file__), capture_output=True, text=True)
        
        print("STDOUT:")
        print(result.stdout)
        
        if result.stderr:
            print("STDERR:")
            print(result.stderr)
            
        print(f"\nTest suite exit code: {result.returncode}")
        
        if result.returncode == 0:
            print("✅ All tests passed!")
        else:
            print("❌ Some tests failed or encountered errors.")
            
    except FileNotFoundError:
        print("❌ pytest not found. Please install pytest:")
        print("   pip install pytest")
        return False
    except Exception as e:
        print(f"❌ Error running tests: {e}")
        return False
    
    return result.returncode == 0

def test_imports():
    """Test if all modules can be imported correctly."""
    print("\n" + "-" * 40)
    print("Testing module imports...")
    print("-" * 40)
    
    modules_to_test = [
        'canadians',
        'immigrants', 
        'model_functions',
        'data_dashboard'
    ]
    
    for module in modules_to_test:
        try:
            __import__(module)
            print(f"✅ {module}")
        except ImportError as e:
            print(f"❌ {module}: {e}")
            return False
        except Exception as e:
            print(f"⚠️  {module}: {e}")
    
    return True

if __name__ == "__main__":
    print("Testing imports first...")
    
    if test_imports():
        print("\n✅ All imports successful!")
        print("\nRunning test suite...")
        success = run_tests()
        
        if success:
            print("\n🎉 Project is ready to run!")
            print("\nTo start the application:")
            print("   python main.py")
            print("   # OR")
            print("   cd src/ && python data_dashboard.py")
        else:
            print("\n⚠️  Please fix test failures before running the application.")
    else:
        print("\n❌ Import issues found. Please check the project structure.")