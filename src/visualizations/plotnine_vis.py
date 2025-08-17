from plotnine import ggplot, aes, geom_bar
import pandas as pd

def create_plotnine_bar_chart(data):
    df = pd.DataFrame(data)
    plot = (ggplot(df, aes(x='category', y='value')) +
            geom_bar(stat='identity'))
    return plot