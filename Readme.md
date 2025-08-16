# Discount Calculator Assignment

## Assignment Description

This assignment demonstrates the implementation of a discount calculation function with user input handling. The program applies a discount to an item's price only if the discount percentage meets a minimum threshold.

## Requirements

### Part 1: Function Implementation
Create a function named `calculate_discount(price, discount_percent)` that:
- Takes two parameters: `price` (original price) and `discount_percent` (discount percentage)
- Applies the discount **only if** the discount is 20% or higher
- Returns the final price after discount (if applied) or the original price (if not applied)

### Part 2: User Interface
Using the `calculate_discount` function:
- Prompt the user to enter the original price of an item
- Prompt the user to enter the discount percentage
- Print the final price after applying the discount logic

## Solution Overview

The solution consists of:
1. **Function Definition**: `calculate_discount()` with conditional discount logic
2. **User Input**: Two `input()` statements to collect price and discount
3. **Function Call**: Pass user inputs to the function
4. **Output**: Display the calculated final price

## Code Structure

```python
def calculate_discount(price, discount_percent):
    # Function logic here
    
# User input collection
price = float(input("Enter the original price: "))
discount = float(input("Enter the discount percentage: "))

# Function execution and output
final_price = calculate_discount(price, discount)
print(f"Final price: {final_price}")
```

## How It Works

### Discount Logic
- **If discount ≥ 20%**: Calculate and apply the discount
  - Formula: `final_price = price - (price × discount_percent ÷ 100)`
- **If discount < 20%**: Return original price unchanged



## Running the Program

1. **Prerequisites**: Python 3.x installed on your system
2. **Execution**: Run the Python file in your terminal/IDE
3. **User Interaction**: 
   - Enter the original price when prompted
   - Enter the discount percentage when prompted
   - View the calculated final price

## Key Programming Concepts Demonstrated

- **Function Definition**: Creating reusable code blocks
- **Parameters and Arguments**: Passing data to functions
- **Conditional Logic**: Using `if/else` statements
- **User Input**: Collecting data with `input()` function
- **Type Conversion**: Converting strings to floats with `float()`
- **Mathematical Operations**: Percentage calculations
- **Return Statements**: Sending results back from functions


## Files Included

- `discount_calculator.py` - Main program file
- `README.md` - This documentation file
