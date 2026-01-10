#!/usr/bin/env python3
"""Remove all breakpoint() calls from test files."""

import os
import re
from pathlib import Path

def main():
    test_dirs = ['test_new_bot_run (atm)', 'test_old_bot_run (atm)']
    total_removed = 0
    files_modified = 0
    
    for test_dir in test_dirs:
        if not os.path.exists(test_dir):
            print(f"Directory not found: {test_dir}")
            continue
            
        for root, dirs, files in os.walk(test_dir):
            for file in files:
                if file.startswith('test_') and file.endswith('.py'):
                    filepath = Path(root) / file
                    
                    with open(filepath, 'r') as f:
                        content = f.read()
                    
                    # Count and remove breakpoints
                    pattern = r'^\s*breakpoint\(\)\s*\n'
                    new_content, count = re.subn(pattern, '', content, flags=re.MULTILINE)
                    
                    if count > 0:
                        with open(filepath, 'w') as f:
                            f.write(new_content)
                        print(f"Removed {count} breakpoint(s) from {filepath}")
                        total_removed += count
                        files_modified += 1
    
    print(f"\nDone! Removed {total_removed} breakpoints from {files_modified} files.")

if __name__ == '__main__':
    main()
