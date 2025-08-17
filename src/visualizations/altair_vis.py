from altair import Chart, X, Y
import pandas as pd

def create_altair_bar_chart(data):
    df = pd.DataFrame(data)
    chart = Chart(df).mark_bar().encode(
        x=X('category:N', title='Category'),
        y=Y('value:Q', title='Value')
    ).properties(
        title='Altair Bar Chart'
    )
    return chart.to_json()