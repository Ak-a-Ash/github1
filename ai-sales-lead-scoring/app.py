import streamlit as st
import pandas as pd
st.set_page_config(page_title="Lead Qualification Assistant",page_icon="🎯",layout="wide")
st.title("🎯 Sales Lead Qualification Assistant")
st.caption("AI Automation / Revenue Ops demo • Explainable qualification score")
df=pd.DataFrame([["Acme Retail","Retail",850,"Yes","CRM automation",30,"Yes"],["Solo Creator","Media",2,"No","Newsletter tool",180,"No"],["Northstar SaaS","Technology",240,"Yes","AI customer support",45,"Yes"],["Greenfield Clinic","Healthcare",95,"Unknown","Workflow automation",90,"Yes"],["Local Cafe","Food",14,"No","Basic website",120,"Yes"]],columns=["lead","industry","employees","budget_confirmed","need","timeline_days","decision_maker"])
up=st.file_uploader("Upload CSV with matching columns",type="csv")
if up: df=pd.read_csv(up)
required=set(df.columns)
expected={"lead","industry","employees","budget_confirmed","need","timeline_days","decision_maker"}
if not expected.issubset(required): st.error("Missing columns: "+", ".join(sorted(expected-required))); st.stop()
def qualify(r):
 s=0; why=[]
 if r.budget_confirmed=="Yes": s+=25; why.append("Budget confirmed +25")
 elif r.budget_confirmed=="Unknown": s+=10; why.append("Budget needs discovery +10")
 if r.decision_maker=="Yes": s+=25; why.append("Decision-maker identified +25")
 if r.timeline_days<=30: s+=25; why.append("Near-term timeline +25")
 elif r.timeline_days<=60: s+=15; why.append("Next 60 days +15")
 if r.employees>=100: s+=15; why.append("Large account +15")
 elif r.employees>=25: s+=8; why.append("Mid-market +8")
 if str(r.need).strip(): s+=10; why.append("Defined need +10")
 return pd.Series([min(s,100),"Hot" if s>=70 else "Warm" if s>=45 else "Nurture"," | ".join(why)])
df[["score","segment","explanation"]]=df.apply(qualify,axis=1)
a,b,c=st.columns(3);a.metric("Leads",len(df));b.metric("Hot leads",int(df.segment.eq("Hot").sum()));c.metric("Avg score",round(df.score.mean(),1))
st.subheader("Follow-up queue");st.dataframe(df.sort_values("score",ascending=False),use_container_width=True,hide_index=True)
st.download_button("Export scored leads",df.sort_values("score",ascending=False).to_csv(index=False),"scored_leads.csv","text/csv")
st.caption("Discovery framework only, not a validated predictive model. Calibrate weights against real conversion data.")
