#!/usr/bin/env python3
import os

# Get the absolute path to the web directory
current_dir = os.path.dirname(os.path.abspath(__file__))
web_dir = os.path.abspath(os.path.join(current_dir, "web"))
templates_dir = os.path.join(web_dir, "templates")

print(f"Current directory: {current_dir}")
print(f"Web directory: {web_dir}")
print(f"Templates directory: {templates_dir}")
print(f"Templates directory exists: {os.path.exists(templates_dir)}")
print(f"Index.html exists: {os.path.exists(os.path.join(templates_dir, 'index.html'))}")

# List all files in templates directory
if os.path.exists(templates_dir):
    print("\nFiles in templates directory:")
    for file in os.listdir(templates_dir):
        print(f"  - {file}") 