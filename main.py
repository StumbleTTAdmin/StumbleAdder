import os
import sys
import subprocess
import shlex

player = sys.argv[1]
count = int(sys.argv[2]) if len(sys.argv) > 2 else 1
print("Starting Flood for " + player + " with " + str(count) + " friend requests.")
for i in range(count):
    subprocess.run(["python3", "add.py", player])