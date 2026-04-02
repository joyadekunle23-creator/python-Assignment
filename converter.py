def converter():
    while True:
        print("CURRENCY CONVERTER")
        print("""THIS IS THE CURRENCY AVAILABLE:
            USD
            EUR
            GBP
            NGN
            JPY
            CAD
            AUD
            CNY
            INY
            ZAR
            GHS
            KES

    """)
        rates = {
            "USD": 1.0,
            "EUR": 0.92,
            "GBP": 0.78,
            "NGN": 1500,
            "JPY": 150,
            "CAD": 1.35,
            "AUD": 1.50,
            "CNY": 7.2,
            "INR": 83,
            "ZAR": 19,
            "GHS": 12,
            "KES": 160
            }
        from_currency = input("Enter the currency you have (e.g., USD, EUR, GBP): ").upper()
        to_currency = input("Enter the currency you want to convert to (e.g., USD, EUR, GBP): ").upper()
        amount = float(input(f"Enter the amount in {from_currency}: "))
        
        if from_currency in rates and to_currency in rates:
            usd_amount = amount / rates[from_currency]
            converted_amount = usd_amount * rates[to_currency]
            print(f"Converted amount in {to_currency}: {converted_amount}")
        else:
            print("Invalid currency code.")
            print("please try again")
        break
converter()