import altair as alt
import streamlit as st

st.title("Customer Churn Dashboard")

# Load data
session = st.connection("snowflake").session()
df = session.table("CHURN_DB.PUBLIC.CHURN_PREDICTIONS").to_pandas()

# Current customers with more than 50% churn risk
high_risk = df[(df["ACTUAL_CHURN"] == 0) & (df["CHURN_RISK"] > 0.5)]

# Key numbers
st.metric("Total customers", len(df))
st.metric("Customers who already left", df["ACTUAL_CHURN"].sum())
st.metric("Current customers at high risk", len(high_risk))

# Chart
# Chart
st.subheader("Average churn risk by contract type")
avg_risk = df.groupby("CONTRACT", as_index=False)["CHURN_RISK"].mean()
chart = alt.Chart(avg_risk).mark_bar().encode(x="CONTRACT", y="CHURN_RISK")
st.altair_chart(chart)

# Table
st.subheader("Top 20 high-risk customers")
st.dataframe(high_risk.sort_values("CHURN_RISK", ascending=False).head(20))