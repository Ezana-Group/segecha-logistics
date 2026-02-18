"""
cPanel / Passenger WSGI entry point.
Passenger looks for the 'application' object.
"""
import sys
import os

# Ensure app directory is on the path
app_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, app_dir)
os.chdir(app_dir)

from app import app as application
