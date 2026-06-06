import random
import keyboard
import time
Stock_market={
    "NVDA" : 215.75,
    "AAPL" : 200.00,
    "MSFT" : 190.50,
    "AMZN" : 500.25,
    "AVGO" : 455.55,
    "META" : 605.05,
    "NFLX" : 945.00,
    "TSLA" : 1585.75,
    "COST" : 100.25,
    "GOOGL" : 1030.00,
    "PLTR" : 50.00,
    "DELL" : 145.25,
    "CRWD" : 895.50}
print("press q to exit")
while True:
    if keyboard.is_pressed("q"):
        print ("goodbye")
        break
    
    print("=== 📈 dynamic stock stimulation 📈 ===")
    for ticker, price in Stock_market.items():

        change = random.uniform(-0.05, 0.05)
        new_price = round(price * (1+change), 2)
        Stock_market[ticker]= new_price
        print (ticker,new_price)


    time.sleep(2)
