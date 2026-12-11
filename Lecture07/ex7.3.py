from lib_lecture07 import random_poisson
import matplotlib.pyplot as plt
import numpy as np
import scipy

def main():
    mean = 3.2

    n_experiments = 100_000
    events = np.empty(n_experiments)

    for i in range(n_experiments):
        events[i] = random_poisson(mean)

    print("media attesa : ", mean)  

    mean = np.mean(events)
    variance = np.var(events)
    skewness = scipy.stats.skew(events)
    kurtosis = scipy.stats.kurtosis(events)

    print(f"mean : {mean}, variance : {variance}, skewness : {skewness}, kurtosis : {kurtosis}")
    fig, ax = plt.subplots ()
    ax.set_title('piosson')
    ax.hist(x_coord, bins = 100)
    


    plt.show()
if __name__ == "__main__":
    main()