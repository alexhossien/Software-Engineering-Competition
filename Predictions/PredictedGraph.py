import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import make_interp_spline

class PredictedGraph:
    """Class for creating graphs for predicted stock prices."""

    def __init__(self):
        pass

    def update(self, predicted_prices) -> plt.Figure:
        """Update graph with predicted stock prices."""
        try:
            #dates = np.arange(len(predicted_prices))
            x_new = np.linspace(0, len(predicted_prices) - 1, 300)
            spl = make_interp_spline(range(len(predicted_prices)), predicted_prices, k = 3)
            prices_smooth = spl(x_new)

            fig, ax = plt.subplots()
            ax.plot(x_new, prices_smooth, marker = 'o', markersize = 3, color = 'b')
            ax.xaxis.set_visible(False)
            ax.set_ylabel('Predicted Price')
            ax.set_xlabel('Time')
            ax.set_title('Predicted Stock Prices')
            return fig
        except Exception as e:
            print(f'An error occurred: {e}')