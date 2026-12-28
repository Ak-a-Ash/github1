import streamlit as st
import pandas as pd
st.set_page_config(page_title="Support Ticket Prioritizer",page_icon="🎫",layout="wide")
st.title("🎫 Support Ticket Prioritizer")
st.caption("AI Product / Product Ops prototype • Explainable triage • No API key required")
data=[["T-1001","Acme Ltd","Checkout is down; customers cannot pay","Enterprise","Frustrated",1],["T-1002","Mira S","How can I export a report?","Free","Neutral",8],["T-1003","Northstar","Records disappeared after sync","Pro","Upset",3],["T-1004","Arun K","Please add dark mode","Free","Positive",22],["T-1005","Bluebird","Team members are locked out","Enterprise","Frustrated",5]]
df=pd.DataFrame(data,columns=["ticket_id","customer","description","plan","sentiment","age_hours"])
def triage(r):
 t=r.description.lower(); score=0; why=[]
 if any(k in t for k in ["down","cannot pay","disappeared"]): score+=50; why.append("Critical workflow/data risk")
 if any(k in t for k in ["locked out","sync","checkout"]): score+=20; why.append("Core workflow impacted")
 if r.plan=="Enterprise": score+=15; why.append("Enterprise account")
 if r.sentiment in ["Frustrated","Upset"]: score+=10; why.append("Negative sentiment")
 if r.age_hours>=12: score+=10; why.append("Aging ticket")
 return pd.Series([min(score,100),"P1 Urgent" if score>=60 else "P2 High" if score>=35 else "P3 Normal","; ".join(why) or "No major risk signals"])
up=st.file_uploader("Upload CSV: ticket_id, customer, description, plan, sentiment, age_hours",type="csv")
if up: df=pd.read_csv(up)
need={"ticket_id","customer","description","plan","sentiment","age_hours"}
if not need.issubset(df.columns): st.error("Missing columns: "+", ".join(sorted(need-set(df.columns)))); st.stop()
df[["score","priority","reasoning"]]=df.apply(triage,axis=1)
a,b,c=st.columns(3); a.metric("Tickets",len(df)); b.metric("Urgent / High",int(df.score.ge(35).sum())); c.metric("Enterprise",int(df.plan.str.lower().eq("enterprise").sum()))
st.subheader("Prioritized queue"); st.dataframe(df.sort_values("score",ascending=False),use_container_width=True,hide_index=True)
st.download_button("Export triage queue",df.sort_values("score",ascending=False).to_csv(index=False),"triage_queue.csv","text/csv")
st.info("Portfolio demo using transparent heuristics, not a production AI classifier. Validate priority rules with support teams.")
