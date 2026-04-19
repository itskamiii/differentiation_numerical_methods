import math

def evaluate_function(func_str, x_val):
    """
    Safely evaluates a mathematical function string for a given x.
    Supports basic python math functions (like sin, cos, exp).
    """
    allowed_names = {k: v for k, v in math.__dict__.items() if not k.startswith("__")}
    allowed_names['x'] = x_val
    try:
        return eval(func_str, {"__builtins__": {}}, allowed_names)
    except Exception as e:
        print(f"\nError evaluating function: {e}")
        print("Ensure you use proper Python syntax (e.g., 'x**2' instead of 'x^2', '2*x' instead of '2x').")
        return None

def forward_difference(f_str, x, h):
    return (evaluate_function(f_str, x + h) - evaluate_function(f_str, x)) / h

def backward_difference(f_str, x, h):
    return (evaluate_function(f_str, x) - evaluate_function(f_str, x - h)) / h

def central_difference(f_str, x, h):
    return (evaluate_function(f_str, x + h) - evaluate_function(f_str, x - h)) / (2 * h)

def second_derivative_central(f_str, x, h):
    return (evaluate_function(f_str, x + h) - 2 * evaluate_function(f_str, x) + evaluate_function(f_str, x - h)) / (h ** 2)

def main():
    print("=== Numerical Differentiation Calculator ===")
    
    func_str = input("Enter the function in terms of x (e.g., sin(x) + x**2): ")

    try:
        x = float(input("Enter the value of x: "))
        h = float(input("Enter the step size h (e.g., 0.01): "))
    except ValueError:
        print("Invalid input. Please enter valid numerical values for x and h.")
        return

    print("\nChoose a numerical method for the First Derivative:")
    print("1. Forward Difference")
    print("2. Backward Difference")
    print("3. Central Difference")

    choice = input("Enter your choice (1/2/3): ")

    first_deriv = None
    if choice == '1':
        first_deriv = forward_difference(func_str, x, h)
        method_name = "Forward Difference"
    elif choice == '2':
        first_deriv = backward_difference(func_str, x, h)
        method_name = "Backward Difference"
    elif choice == '3':
        first_deriv = central_difference(func_str, x, h)
        method_name = "Central Difference"
    else:
        print("\nInvalid choice. Defaulting to Central Difference.")
        first_deriv = central_difference(func_str, x, h)
        method_name = "Central Difference"

    second_deriv = second_derivative_central(func_str, x, h)

    if first_deriv is not None and second_deriv is not None:
        print("\n=== Results ===")
        print(f"Function: f(x) = {func_str}")
        print(f"Evaluated at x = {x} with step size h = {h}")
        print(f"First Derivative ({method_name}): {first_deriv:.6f}")
        print(f"Second Derivative (Central Difference): {second_deriv:.6f}")

if __name__ == "__main__":
    main()