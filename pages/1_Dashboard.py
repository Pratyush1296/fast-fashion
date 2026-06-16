import streamlit as st
import pandas as pd
import plotly.express as px
from utils import require_login, sidebar, get_df, kpi, money, page_header, style_plot

require_login(); sidebar(); df = get_df()
page_header("Executive Dashboard", "A couture command center for inventory value, product health, and markdown opportunities.", "Maison overview")

c1,c2,c3,c4,c5,c6 = st.columns(6)
with c1: kpi("Inventory Value", money(df.total_value.sum()), "+12% vs last month", "💎")
with c2: kpi("Healthy", int((df.status=='Healthy').sum()), "runway ready", "🟢")
with c3: kpi("Watch List", int((df.status=='Watch').sum()), "needs styling", "🟡")
with c4: kpi("At-Risk", int((df.status=='At Risk').sum()), "markdown candidates", "🔴")
with c5: kpi("Recovery", money(df.estimated_recovery.sum()), "projected", "₹")
with c6: kpi("Margin Saved", money(df.margin_preserved.sum()), "estimated", "✦")

left, mid, right = st.columns([1.05,1.1,.95], gap="large")
with left:
    fig = px.pie(df, names="status", title="Inventory Health Mix", hole=.52)
    st.plotly_chart(style_plot(fig), use_container_width=True)
with mid:
    risk = df.groupby("category", as_index=False).risk_score.mean().sort_values("risk_score", ascending=False)
    fig = px.bar(risk, x="category", y="risk_score", title="Category Risk Runway")
    st.plotly_chart(style_plot(fig), use_container_width=True)
with right:
    st.markdown("<div class='editorial-card'><span class='pill'>AI Insights</span><h3>Today’s retail whispers</h3>", unsafe_allow_html=True)
    top = df.sort_values("risk_score", ascending=False).head(4)
    for _, r in top.iterrows():
        st.markdown(f"<p><b>{r.product_name}</b><br><span class='small'>{r.category} · risk {r.risk_score} · try {r.suggested_discount}% markdown</span></p>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

weekly = pd.DataFrame({"week":["May 1","May 8","May 15","May 22","May 29","Jun 5","Jun 12"], "sales":[185,210,198,240,226,255,238]})
fig = px.line(weekly, x="week", y="sales", markers=True, title="Weekly Sales Trend")
st.plotly_chart(style_plot(fig, 340), use_container_width=True)
