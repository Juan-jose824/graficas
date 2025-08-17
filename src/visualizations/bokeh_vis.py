from bokeh.plotting import figure, output_file, save
from bokeh.io import show
import pandas as pd

def create_bokeh_bar_chart(data, title="Bokeh Bar Chart", x_label="X-axis", y_label="Y-axis"):
    df = pd.DataFrame(data)
    p = figure(title=title, x_axis_label=x_label, y_axis_label=y_label)

    p.vbar(x=df['category'], top=df['value'], width=0.9)

    output_file("bokeh_bar_chart.html")
    save(p)
    show(p)