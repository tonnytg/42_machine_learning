import sys
import pandas as pd

if __name__ == '__main__' :

    try:
        db = pd.read_csv('model.csv')
        theta0 = db['theta0'].iloc[0]
        theta1 = db['theta1'].iloc[0]
    except:
        print('NOK\nAbort: You must have a model.csv.')
        sys.exit(-1)

    Ans = input("Insert mileage (in km): ")
    try:
        Ans_float = float(Ans)
        if Ans_float < 0:
            print('Canceled: You must insert a positive value.')
            sys.exit(-1)
    except:
        print('Canceled: You must insert a numeric value.')
        sys.exit(-1)

    price = theta0 + Ans_float * theta1
    print("The estimated car's price: " + str(int(price)))
