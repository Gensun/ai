def hello():
    return "Hello, World!"

def uppercase_decorator(func):
    def wrapper(*args, **kwargs):
        print("Before calling the function.")
        original_result = func(*args, **kwargs)
        modified_result = original_result.upper()
        print("After calling the function.")
        return modified_result

    return wrapper

hello = uppercase_decorator(hello)  # This will not modify the output since we are not using the decorated function.
print(hello()) # Calling the original function without decoration

@uppercase_decorator
def greet(name):
    return f"hello, {name}!"

print(greet("Alice"))  # Calling the decorated function