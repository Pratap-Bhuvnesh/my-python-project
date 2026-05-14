from utils.math import divide

try:
    #print(divide(9,0))
    print(divide(0,3))
except ValueError as e:
    print(f"Error: {e}")