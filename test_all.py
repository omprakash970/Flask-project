#!/usr/bin/env python
"""Test script to verify the Flask application works correctly."""
import sys
import os

print("=" * 50)
print("Flask Application Test")
print("=" * 50)

# Test 1: Import Flask
print("\n[1] Testing Flask import...")
try:
    from flask import Flask
    print("✓ Flask imported successfully")
except Exception as e:
    print(f"✗ Flask import failed: {e}")
    sys.exit(1)

# Test 2: Import required libraries
print("\n[2] Testing Pandas import...")
try:
    import pandas as pd
    print("✓ Pandas imported successfully")
except Exception as e:
    print(f"✗ Pandas import failed: {e}")
    sys.exit(1)

print("\n[3] Testing Matplotlib import...")
try:
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    print("✓ Matplotlib imported successfully")
except Exception as e:
    print(f"✗ Matplotlib import failed: {e}")
    sys.exit(1)

# Test 3: Test the app module
print("\n[4] Testing app.py import...")
try:
    from app import create_student_chart
    print("✓ app.py imported successfully")
except Exception as e:
    print(f"✗ app.py import failed: {e}")
    sys.exit(1)

# Test 4: Create the chart
print("\n[5] Testing chart creation...")
try:
    df = create_student_chart()
    print("✓ Chart created successfully")
    print(f"\nDataFrame shape: {df.shape}")
    print(f"Columns: {df.columns.tolist()}")
    print(f"\nDataFrame preview:\n{df.head()}")
except Exception as e:
    print(f"✗ Chart creation failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test 5: Check if chart file exists
print("\n[6] Checking if chart file exists...")
if os.path.exists('static/student_performance.png'):
    print("✓ Chart file exists at static/student_performance.png")
    file_size = os.path.getsize('static/student_performance.png')
    print(f"  File size: {file_size} bytes")
else:
    print("✗ Chart file not found")
    sys.exit(1)

# Test 6: Check if template exists
print("\n[7] Checking if HTML template exists...")
if os.path.exists('templates/index.html'):
    print("✓ Template file exists at templates/index.html")
else:
    print("✗ Template file not found")
    sys.exit(1)

print("\n" + "=" * 50)
print("All tests passed! ✓")
print("=" * 50)
print("\nYou can now access the Flask app at: http://localhost:5000/")
print("Run: python app.py")

