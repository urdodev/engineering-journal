import sys
print("Mensaje normal")
print("Mensaje de error", file=sys.stderr)
sys.exit(3)