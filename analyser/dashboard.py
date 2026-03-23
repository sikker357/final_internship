import dash
from dash import dcc, html
import plotly.express as px
import pandas as pd
from db.database import get_all_jobs

def build_df():
    jobs = get_all_jobs()
    return pd.DataFrame([{
        "title": j.title, "company": j.company, "location": j.location,
        "posted_date": j.posted_date, "source": j.source,
        "alignment_score": j.alignment_score
    } for j in jobs])

app = dash.Dash(__name__)

df = build_df()

app.layout = html.Div([
    html.H1("🧠 Sonador's Job Intelligence Dashboard"),

    dcc.Graph(figure=px.bar(
        df.groupby("company").size().reset_index(name="count").sort_values("count", ascending=False).head(20),
        x="company", y="count", title="Jobs by Company"
    )),

    dcc.Graph(figure=px.histogram(
        df, x="alignment_score", nbins=20, title="Alignment Score Distribution"
    )),

    dcc.Graph(figure=px.scatter(
        df, x="posted_date", y="alignment_score", color="source",
        hover_data=["title", "company"], title="Jobs Timeline vs Alignment"
    )),

    dcc.Graph(figure=px.pie(
        df, names="source", title="LinkedIn vs Google Jobs Split"
    ))
])

if __name__ == "__main__":
    app.run(debug=True)
