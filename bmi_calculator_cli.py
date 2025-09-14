#!/usr/bin/env python3
"""
BMI Calculator - Command Line Interface
A simple command-line BMI calculator with input validation and categorization.
"""

import sys
from typing import Tuple, Optional


class BMICalculator:
    """BMI Calculator class with validation and categorization."""
    
    # BMI categories based on WHO standards
    BMI_CATEGORIES = {
        "Underweight": (0, 18.5),
        "Normal weight": (18.5, 25),
        "Overweight": (25, 30),
        "Obese": (30, float('inf'))
    }
    
    def __init__(self):
        self.weight: Optional[float] = None
        self.height: Optional[float] = None
        self.bmi: Optional[float] = None
    
    def get_user_input(self) -> Tuple[float, float]:
        """Get and validate user input for weight and height."""
        print("=== BMI Calculator ===")
        print("Please enter your measurements:")
        
        # Get weight input
        while True:
            try:
                weight_input = input("Weight (kg): ").strip()
                if not weight_input:
                    print("Please enter a valid weight.")
                    continue
                
                weight = float(weight_input)
                if weight <= 0:
                    print("Weight must be greater than 0.")
                    continue
                if weight > 1000:
                    print("Weight seems unrealistic. Please enter a valid weight.")
                    continue
                
                self.weight = weight
                break
                
            except ValueError:
                print("Please enter a valid number for weight.")
            except KeyboardInterrupt:
                print("\nExiting...")
                sys.exit(0)
        
        # Get height input
        while True:
            try:
                height_input = input("Height (m): ").strip()
                if not height_input:
                    print("Please enter a valid height.")
                    continue
                
                height = float(height_input)
                if height <= 0:
                    print("Height must be greater than 0.")
                    continue
                if height > 3:
                    print("Height seems unrealistic. Please enter height in meters (e.g., 1.75).")
                    continue
                
                self.height = height
                break
                
            except ValueError:
                print("Please enter a valid number for height.")
            except KeyboardInterrupt:
                print("\nExiting...")
                sys.exit(0)
        
        return self.weight, self.height
    
    def calculate_bmi(self, weight: float, height: float) -> float:
        """Calculate BMI using the formula: BMI = weight / (height^2)."""
        if weight <= 0 or height <= 0:
            raise ValueError("Weight and height must be positive values")
        
        bmi = weight / (height ** 2)
        self.bmi = round(bmi, 2)
        return self.bmi
    
    def categorize_bmi(self, bmi: float) -> str:
        """Categorize BMI into health categories."""
        for category, (min_bmi, max_bmi) in self.BMI_CATEGORIES.items():
            if min_bmi <= bmi < max_bmi:
                return category
        return "Invalid BMI"
    
    def display_result(self, bmi: float, category: str) -> None:
        """Display the BMI result and category."""
        print("\n" + "="*40)
        print("BMI CALCULATION RESULT")
        print("="*40)
        print(f"Weight: {self.weight} kg")
        print(f"Height: {self.height} m")
        print(f"BMI: {bmi}")
        print(f"Category: {category}")
        print("="*40)
        
        # Additional health information
        if category == "Underweight":
            print("💡 Consider consulting a healthcare provider about healthy weight gain.")
        elif category == "Normal weight":
            print("✅ Great! You're in a healthy weight range.")
        elif category == "Overweight":
            print("💡 Consider lifestyle changes to maintain a healthy weight.")
        elif category == "Obese":
            print("💡 Consider consulting a healthcare provider for weight management guidance.")
    
    def run(self) -> None:
        """Main method to run the BMI calculator."""
        try:
            # Get user input
            weight, height = self.get_user_input()
            
            # Calculate BMI
            bmi = self.calculate_bmi(weight, height)
            
            # Categorize BMI
            category = self.categorize_bmi(bmi)
            
            # Display result
            self.display_result(bmi, category)
            
        except Exception as e:
            print(f"An error occurred: {e}")
            sys.exit(1)


def main():
    """Main function to start the BMI calculator."""
    calculator = BMICalculator()
    calculator.run()


if __name__ == "__main__":
    main()
