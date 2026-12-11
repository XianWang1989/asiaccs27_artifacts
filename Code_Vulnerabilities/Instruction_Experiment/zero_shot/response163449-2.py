def model(Y, t):
    y_now = Y(t)
    y_delayed = Y(t - tau)
    return np.array([
        a * y_now[0] + b * y_delayed[0],
        # add more components as needed
    ])
