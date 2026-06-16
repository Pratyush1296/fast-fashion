import streamlit as st
import pandas as pd
import plotly.express as px
from utils import require_login, sidebar, get_df, page_header, style_plot

require_login(); sidebar(); df = get_df()
page_header("Analytics Dashboard", "Business intelligence for trend, category, stock, and risk performance.", "Fashion BI")

cat = st.multiselect("Category", sorted(df.category.unique()), default=sorted(df.category.unique())[:5])
view = df[df.category.isin(cat)] if cat else df

c1,c2 = st.columns(2, gap="large")
with c1:
    fig = px.scatter(view, x="stock_qty", y="weekly_sales", color="status", size="total_value", hover_name="product_name", title="Stock vs Sales Velocity")
    st.plotly_chart(style_plot(fig), use_container_width=True)
with c2:
    fig = px.box(view, x="category", y="risk_score", color="category", title="Inventory Risk by Category")
    st.plotly_chart(style_plot(fig), use_container_width=True)

monthly = pd.DataFrame({"month":["Jan","Feb","Mar","Apr","May","Jun","Jul"],"revenue":[320000,370000,410000,500000,455000,390000,445000]})
fig = px.bar(monthly, x="month", y="revenue", title="Monthly Revenue Performance")
st.plotly_chart(style_plot(fig, 350), use_container_width=True)
fig = px.line(df.groupby("category", as_index=False).weekly_sales.sum(), x="category", y="weekly_sales", markers=True, title="Category Sales Performance")
st.plotly_chart(style_plot(fig, 350), use_container_width=True)
