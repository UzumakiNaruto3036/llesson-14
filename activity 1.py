def tip_amount(bill_amount, tip_percentage):
    total = bill_amount*(1+0.01*tip_percentage)
    print("the total tip amount is ", total)

tip_amount(100,15)