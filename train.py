import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import pandas as pd
import numpy as np
import sys

def functionst0t1(X_N, Y_N, t0, t1, m, learning_rate):
    tmp0 = np.sum(t0 + t1 * X_N - Y_N)
    tmp1 = np.sum((t0 + t1 * X_N - Y_N) * X_N)
    return (tmp0 / m) * learning_rate, (tmp1 / m) * learning_rate


if __name__ == '__main__' :
    try:
        db = pd.read_csv('data.csv')
    except:
        print('NOK\nAbort: You must have a data.csv.')
        sys.exit(-1)

    X = db['km']       
    Y = db['price']    
    m = db.shape[0]    
    learning_rate = 0.2
    epoch = 1200       

    Xmin, Xmax = X.min(), X.max()
    Ymin, Ymax = Y.min(), Y.max()
    X_N = (X - Xmin) / (Xmax - Xmin)
    Y_N = (Y - Ymin) / (Ymax - Ymin)

    t0, t1 = 0, 0

    for _ in range(epoch):
        tmp0, tmp1 = functionst0t1(X_N, Y_N, t0, t1, m, learning_rate)
        t0 -= tmp0
        t1 -= tmp1

    theta1 = (Ymax - Ymin) / (Xmax - Xmin) * t1
    theta0 = Ymin + (Ymax - Ymin) * t0 - theta1 * Xmin

    with open("model.csv", "w") as f:
        f.write("theta0,theta1\n{},{}".format(theta0, theta1))
    print("Model file created.")

    Y_Estimate = theta0 + theta1 * X
    Total_Sum_Squares = ((Y - Y.mean())**2).sum()
    Total_Sum_Squares_Res = ((Y - Y_Estimate)**2).sum()
    r2 = (1 - (Total_Sum_Squares_Res / Total_Sum_Squares)) * 100

    subplot_titles = [
        'Scatter plot from csv file',
        'Prediction curve: estimatePrice(mileage) = θ0 + (θ1 * mileage)',
        'Scatter plot normalized',
        'Prediction curve normalized'
    ]

    Y_N_Estimate = t0 + t1 * X_N
    subplot_data = [
        (X, Y),
        (X, Y, Y_Estimate, 'r'),
        (X_N, Y_N),
        (X_N, Y_N, Y_N_Estimate, 'r')
    ]

    fig, axs = plt.subplots(nrows=2, ncols=2, figsize=(20, 30))
    for ax, title, data in zip(axs.ravel(), subplot_titles, subplot_data):
        if len(data) == 2:
            x_data, y_data = data
            ax.scatter(x_data, y_data)
        else:
            x_data, y_data, y_estimate, color = data
            ax.scatter(x_data, y_data)
            ax.plot(x_data, y_estimate, c=color)

        ax.set_title(title)
        ax.tick_params(axis='both', labelsize=8)
        ax.set_xlabel('Km')
        ax.set_ylabel('Price')
        ax.get_xaxis().set_major_formatter(ticker.FuncFormatter(lambda x, p: format(int(x), ',')))
        ax.get_yaxis().set_major_formatter(ticker.FuncFormatter(lambda y, p: format(int(y), ',')))

    if len(sys.argv) == 1:
        plt.show()
    else:
        plt.show(block=False)
        plt.pause(int(sys.argv[1]))
        plt.close()
