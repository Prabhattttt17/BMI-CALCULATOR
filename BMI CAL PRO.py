def calculate_bmi(weight, height):
    try:
        bmi = weight / (height ** 2)
        return round(bmi, 2)
    except ZeroDivisionError:
        return "Height cannot be zero."


def get_bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 24.9:
        return "Normal weight"
    elif 25 <= bmi < 29.9:
        return "Overweight"
    else:
        return "Obesity"


def main():
    print("=== BMI Calculator ===")
    
    try:
        weight = float(input("Enter your weight in kilograms (kg): "))
        height = float(input("Enter your height in meters (m): "))

        bmi = calculate_bmi(weight, height)
        
        if isinstance(bmi, str):
            print("Error:", bmi)
        else:
            category = get_bmi_category(bmi)
            print(f"\nYour BMI is: {bmi}")
            print(f"Category: {category}")

    except ValueError:
        print("Please enter valid numeric input.")

if __name__ == "__main__":
    main()
