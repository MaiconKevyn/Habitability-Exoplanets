import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import warnings

warnings.filterwarnings('ignore')

def plot_habitability_distribution(df, title):
    fig = plt.figure(figsize=(9, 6))
    df['P_HABITABLE'].value_counts(normalize=True, ascending=False).plot(
        kind='bar', color=['navy', 'orange', 'green'], alpha=0.8, rot=0)
    plt.title(title)
    plt.show()

def plot_detection_methods_heatmap(df):
    by_p_detec = (df
                .groupby('P_DETECTION')
                .filter(lambda x: len(x) > 5)
                .groupby(['P_DETECTION', 'P_YEAR'])
                .size()
                .unstack()
               )
    plt.figure(figsize=(12, 12))
    g = sns.heatmap(
        by_p_detec, 
        square=True, 
        cbar_kws={'fraction': 0.01}, 
        cmap='OrRd',
        linewidth=1
    )
    g.set_xlabel('Year')
    g.set_ylabel('Detection Methods')
    plt.show()

def plot_habitability_vs_detection(df):
    filtered_data = df[df['P_DETECTION'].isin(['Radial Velocity','Transit'])]
    if not filtered_data.empty:
        with sns.axes_style(style='ticks'):
            g = sns.catplot(x="P_HABITABLE", col="P_DETECTION", col_wrap=2, 
                            data=filtered_data, kind="count", height=4.0, aspect=1.0, 
                            palette="icefire")
            g.set_axis_labels("Habitability", "Count")
            g.set_titles("Detection Method: {col_name}")
            plt.show()

def plot_habitability_vs_spectral_type(df):
    with sns.axes_style(style='ticks'):
        g = sns.catplot(x="P_HABITABLE", col="S_TYPE_TEMP", col_wrap=4, 
                        data=df, kind="count", height=2.5, aspect=1.0, 
                        palette='icefire')
        g.set_axis_labels("Habitability", "Count")
        g.set_titles("Spectral Type: {col_name}")
        plt.show()

def plot_habitability_esi_scatter(df, x_col='P_MASS'):
    fig = px.scatter(df, x=x_col, y='P_ESI', color='P_HABITABLE',
                     hover_name='P_NAME', log_x=True, size_max=30, color_continuous_scale='viridis')
    fig.update_xaxes(title_text=f'Planet {x_col.split("_")[-1].capitalize()}')
    fig.update_yaxes(title_text='Earth Similarity Index (ESI)')
    fig.update_layout(coloraxis_colorbar_title='Habitability')
    fig.show()
