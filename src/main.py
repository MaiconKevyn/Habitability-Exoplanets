from data_loader import load_catalog_data, balance_dataset
from visualizations import (plot_habitability_distribution, 
                            plot_detection_methods_heatmap,
                            plot_habitability_vs_detection,
                            plot_habitability_vs_spectral_type,
                            plot_habitability_esi_scatter)

def main():
    print("Loading datasets...")
    catalog_df = load_catalog_data()
    
    print("Dataset info:")
    print(catalog_df.info())

    print("\nPlotting initial habitability distribution...")
    plot_habitability_distribution(catalog_df, 
                                   'Habitability Indicator No (0) / Conservatively Yes (1) / Optimistically Yes (2)')

    print("\nBalancing dataset via oversampling...")
    balanced_df = balance_dataset(catalog_df)
    plot_habitability_distribution(balanced_df, 
                                   'Habitability Indicator after Oversampling (Balanced Dataset)')
    
    print("\nPlotting detection methods heatmap...")
    plot_detection_methods_heatmap(balanced_df)
    
    print("\nPlotting habitability vs detection methods...")
    plot_habitability_vs_detection(balanced_df)
    
    print("\nPlotting habitability vs spectral type...")
    plot_habitability_vs_spectral_type(balanced_df)

    print("\nPlotting interactive ESI scatter plots (Mass, Radius, Eccentricity)...")
    plot_habitability_esi_scatter(balanced_df, x_col='P_MASS')
    plot_habitability_esi_scatter(balanced_df, x_col='P_RADIUS')
    plot_habitability_esi_scatter(balanced_df, x_col='P_ECCENTRICITY')

if __name__ == "__main__":
    main()
