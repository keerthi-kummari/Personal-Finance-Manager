def validate_amount(amount):
    try:
        return float(amount)
    except:
        print("Invalid amount!")
        return None