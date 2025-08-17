from plotly import graph_objs as go

def create_bar_chart(data, x_column, y_column):
    """
    Crea un gráfico de barras usando Plotly a partir de un diccionario de listas.
    """
    fig = go.Figure(data=[go.Bar(x=data[x_column], y=data[y_column])])
    fig.update_layout(
        title=f'{y_column} por {x_column}',
        xaxis_title=x_column,
        yaxis_title=y_column
    )
    return fig  # Devuelve un objeto Figure listo para renderizar
