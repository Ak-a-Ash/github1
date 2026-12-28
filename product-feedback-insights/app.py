import streamlit as st
import pandas as pd
import plotly.express as px
st.set_page_config(page_title="Product Feedback Insights",page_icon="💡",layout="wide")
st.title("💡 Product Feedback Insights")
st.caption("AI Product Manager / Product Analyst demo • Feedback themes and prioritization")
df=pd.DataFrame([["Checkout confusing; payment failed","Checkout","Negative","New",18],["Please add dark mode","Experience","Positive","Returning",7],["Search results are slow","Search","Negative","Returning",15],["Love the simple onboarding","Onboarding","Positive","New",11],["Need Excel export for reporting","Reporting","Neutral","Business",13],["Mobile app crashes on photo upload","Mobile","Negative","Returning",22],["Would like team collaboration","Collaboration","Neutral","Business",10],["Subscription is too expensive","Pricing","Negative","New",14],["Dashboard is great; add filters","Analytics","Positive","Business",6]],columns=["feedback","product_area","sentiment","customer_type","votes"])
up=st.file_uploader("Upload CSV: feedback, product_area, sentiment, customer_type, votes",type="csv")
if up: df=pd.read_csv(up)
required={"feedback","product_area","sentiment","customer_type","votes"}
if not required.issubset(df.columns): st.error("Missing columns: "+", ".join(sorted(required-set(df.columns)))); st.stop()
negative=df.sentiment.astype(str).str.lower().eq("negative")
df["priority_score"]=(df.votes.clip(lower=0)*.6+negative.astype(int)*10).round(1)
df["suggested_action"]=df.sentiment.astype(str).str.lower().map({"negative":"Investigate pain / reduce friction","neutral":"Validate demand and use case","positive":"Protect experience; explore expansion"}).fillna("Review feedback")
a,b,c=st.columns(3);a.metric("Feedback items",len(df));b.metric("Negative",int(negative.sum()));c.metric("Votes",int(df.votes.sum()))
area=df.groupby("product_area",as_index=False).agg(votes=("votes","sum"))
st.plotly_chart(px.bar(area,x="product_area",y="votes",title="Votes by product area"),use_container_width=True)
st.subheader("Prioritized feedback backlog");st.dataframe(df.sort_values("priority_score",ascending=False),use_container_width=True,hide_index=True)
st.download_button("Export backlog",df.sort_values("priority_score",ascending=False).to_csv(index=False),"feedback_backlog.csv","text/csv")
st.warning("Sentiment is sample/user-provided, not LLM-generated. Prioritization is a lightweight proxy; combine with impact, effort and research.")
