import numpy as np
import matplotlib.pyplot as plt
from lib_lecture07 import esperimento

def main():
    t_0 = 1/0.8
    t_M = 4
    n_experiments = 100_000
    events = np.empty(n_experiments)

    for i in range(n_experiments):
        events[i] = esperimento(t_0, t_M)  

    mean = np.mean(events)
    
    print("media attesa : ", t_M / t_0)
    print(mean)

    fig, ax = plt.subplots ()
    ax.set_title('piosson')
    ax.hist(events, bins = 100)
    
    plt.show()

if __name__ == "__main__":
    main()