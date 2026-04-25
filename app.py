import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output

url = "https://raw.githubusercontent.com/owid/covid-19-data/master/public/data/owid-covid-data.csv"

df = pd.read_csv(url)
df['date'] = pd.to_datetime(df['date'])

# Exclure les groupes continentaux, garder uniquement les pays
df_monde = df[df['iso_code'].str.len() == 3].copy()
df_monde = df_monde.dropna(subset=['new_cases'])

pays_liste = df_monde['location'].unique()
pays_liste=sorted(pays_liste)

app = Dash(__name__)

app.layout = html.Div([

    html.H1("Dashboard COVID-19 — Monde"),

    html.P(
        "Source : Our World in Data",
        style={'color': 'gray', 'fontSize': '14px'}
    ),

    dcc.Dropdown(
        id='pays-selector',
        options=[{'label': pays, 'value': pays} for pays in pays_liste],
        value='France',
        style={'width': '50%'}
    ),

    dcc.Graph(id='graphe-cas'),
    dcc.Graph(id='carte-monde'),

], style={'fontFamily': 'Arial', 'maxWidth': '1200px', 'margin': 'auto', 'padding': '20px'})


@app.callback(
    Output('graphe-cas', 'figure'),
    Output('carte-monde', 'figure'),
    Input('pays-selector', 'value')
)
def update_graphs(pays_selectionne):
    
    # Filtrer selon le pays choisi
    df_pays = df_monde[df_monde['location'] == pays_selectionne]

    # Graphique courbe
    fig_cas = px.line(
        df_pays,
        x='date',
        y='new_cases',
        title=f'Nouveaux cas — {pays_selectionne}'
    )

    # Carte mondiale
    df_carte = df_monde[df_monde['date'] == df_monde['date'].max()]
    fig_carte = px.choropleth(
        df_carte,
        locations='iso_code',
        color='new_cases',
        hover_name='location',
        title=f'Nouveaux cas dans le monde {df_monde['date'].max().strftime('%d/%m/%Y')}',
        color_continuous_scale='Reds'
    )

    return fig_cas, fig_carte

if __name__ == '__main__':
    app.run(debug=True)