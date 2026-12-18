usd_rate = 129.0 
eur_rate = 140.0
while True:
    currency = input("\nConvert USD or EUR (or type 'q' to quit): ").upper()
    
    if currency == "Q":
        print("Goodbye!")
        break
    elif currency == "USD":
        amount = float(input("Enter anount in USD: "))
        print(f"{amount} USD is equal to {amount * usd_rate:,.2f} KES")
    elif currency == "EUR":
        amount = float(input("Enter amount in EUR: "))
        print (f"{amount} EUR is equal to {amount * eur_rate:,.2f} KES")
    else:
        print("Invalid choice-please type USD, EUR, or Q.")
