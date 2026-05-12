import unittest

from matplotlib.figure import Figure
from plotly.graph_objects import Figure as PlotlyFigure

from src.data_loader import balance_dataset, load_catalog_data
from src.visualizations import (
    plot_detection_methods_heatmap,
    plot_habitability_distribution,
    plot_habitability_esi_scatter,
    plot_habitability_vs_detection,
    plot_habitability_vs_spectral_type,
)


class VisualizationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog_df = load_catalog_data()
        cls.balanced_df = balance_dataset(cls.catalog_df)

    def test_static_plots_return_matplotlib_figures_when_show_is_false(self):
        plots = [
            plot_habitability_distribution(self.catalog_df, "Habitability", show=False),
            plot_detection_methods_heatmap(self.balanced_df, show=False),
            plot_habitability_vs_detection(self.balanced_df, show=False),
            plot_habitability_vs_spectral_type(self.balanced_df, show=False),
        ]

        for plot in plots:
            self.assertIsInstance(plot, Figure)

    def test_interactive_scatter_returns_plotly_figure_when_show_is_false(self):
        figure = plot_habitability_esi_scatter(self.balanced_df, x_col="P_RADIUS", show=False)

        self.assertIsInstance(figure, PlotlyFigure)


if __name__ == "__main__":
    unittest.main()
