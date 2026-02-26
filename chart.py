import plotly.express as px
import plotly.graph_objects as go
import folium
from streamlit import components
from data_utils import footfall_timeseries, top_gates, bins_levels, waste_pie, water_trend, building_occupancy, maintenance_table


def mobility_pulse_line():
    df = footfall_timeseries()
    fig = px.line(df, x='ts', y='count', title='Footfall last 24h')
    if 'pred' in df.columns:
        fig.add_scatter(x=df['ts'], y=df['pred'], mode='lines', name='prediction')
    fig.update_layout(height=300, margin={'t':40})
    return fig


def mobility_pulse_bars():
    df = top_gates()
    fig = px.bar(df, x='gate', y='total', title='Top 5 busy gates')
    fig.update_layout(height=300, margin={'t':40})
    return fig


def mobility_map():
    # create a simple map with fixed coordinates for gates
    locations = {
        'North': (37.7749, -122.4194),
        'South': (37.7710, -122.4230),
        'East': (37.7750, -122.4170),
        'West': (37.7760, -122.4210),
        'Library': (37.7735, -122.4180),
    }
    m = folium.Map(location=[37.7749, -122.4194], zoom_start=15)
    colors = ['green', 'blue', 'red', 'purple', 'orange']
    for idx, (name, coord) in enumerate(locations.items()):
        folium.CircleMarker(location=coord, radius=5, color=colors[idx % len(colors)], popup=name).add_to(m)
    return m


def sustainability_gauges():
    df = bins_levels()
    # pick three sample bins
    top3 = df.sort_values('level', ascending=False).head(3)
    figs = []
    for _, row in top3.iterrows():
        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=row['level'],
            title={'text': f"Bin {int(row['bin_id'])}"},
            gauge={'axis': {'range': [0,100]}},
        ))
        fig.update_layout(height=250, margin={'t':50})
        figs.append(fig)
    return figs


def waste_pie_chart():
    df = waste_pie()
    fig = px.pie(df, names='type', values='amt', title='Waste types today')
    fig.update_layout(height=300, margin={'t':40})
    return fig


def water_line():
    df = water_trend()
    fig = px.line(df, x='date', y='liters_saved', title='Daily savings trend')
    fig.update_layout(height=300, margin={'t':40})
    return fig


def occupancy_bar():
    df = building_occupancy()
    fig = px.bar(df, x='occupancy_rate', y='name', orientation='h', title='Building occupancy %')
    fig.update_layout(height=300, margin={'t':40})
    return fig


def maintenance_table_html():
    df = maintenance_table()
    # style for colour-coding days_to_failure
    def color_rows(val):
        if val < 3:
            color = 'red'
        elif val < 7:
            color = 'orange'
        else:
            color = 'green'
        return f'background-color: {color}'
    styled = df.style.applymap(color_rows, subset=['days_to_failure'])
    return styled
