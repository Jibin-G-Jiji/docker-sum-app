import os
import sys

def main():
    print("--- Docker Sum Application ---")
    # Try to get numbers from command line arguments
    if len(sys.argv) >= 3:
        try:
            num1 = float(sys.argv[1])
            num2 = float(sys.argv[2])
            print(f"Adding numbers from command line arguments: {num1} + {num2}")
            print(f"Result: {num1 + num2}")
            return
        except ValueError:
            print("Invalid command line arguments. Please provide valid numbers.")

    # Try environment variables
    num1_env = os.environ.get("NUM1")
    num2_env = os.environ.get("NUM2")
    if num1_env is not None and num2_env is not None:
        try:
            num1 = float(num1_env)
            num2 = float(num2_env)
            print(f"Adding numbers from environment variables (NUM1, NUM2): {num1} + {num2}")
            print(f"Result: {num1 + num2}")
            return
        except ValueError:
            print("Invalid environment variables. Please ensure NUM1 and NUM2 are numeric.")

    # Default fallback
    print("No arguments or env variables provided. Using default numbers (10 and 20):")
    print("Result: 30.0")

if __name__ == "__main__":
    main()
