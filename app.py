
import streamlit as st
import plotly.express as px

from src.jira_service import get_issues_dataframe
from src.metrics import (
    calculate_release_metrics,
    get_status_counts,
    get_issue_type_counts,
    get_priority_counts,
    get_release_insights,
    get_open_high_priority,
    get_release_summary,
)
from src.release_health import calculate_release_health

st.set_page_config(page_title="ReleaseIQ", page_icon="🚀", layout="wide")

df = get_issues_dataframe()

metrics = calculate_release_metrics(df)
health = calculate_release_health(df)

status_df = get_status_counts(df)
type_df = get_issue_type_counts(df)
priority_df = get_priority_counts(df)
insights = get_release_insights(df)
high_df = get_open_high_priority(df)

st.title("🚀 ReleaseIQ")
st.caption("AI-Powered Engineering Release Intelligence Platform")

c1,c2,c3,c4,c5 = st.columns(5)
c1.metric("Release Health", f"{health['Health Score']}%", health["Status"])
c2.metric("Total Issues", metrics["Total Issues"])
c3.metric("Completed", metrics["Completed"])
c4.metric("In Progress", metrics["In Progress"])
c5.metric("To Do", metrics["To Do"])

st.divider()

st.subheader("Release Progress")
st.progress(metrics["Completion %"]/100)
st.write(f"Overall Completion: **{metrics['Completion %']}%**")

left,right = st.columns(2)

with left:
    fig = px.pie(status_df, names="Status", values="Count", hole=0.45)
    st.plotly_chart(fig, use_container_width=True)

with right:
    fig = px.bar(type_df, x="Type", y="Count", text="Count")
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Priority Distribution")
fig = px.bar(priority_df, x="Count", y="Priority", orientation="h", text="Count")
st.plotly_chart(fig, use_container_width=True)

st.divider()

a,b,c = st.columns(3)
a.metric("Open Issues", insights["Open"])
b.metric("High Priority Open", insights["High"])
c.metric("Completed", insights["Completed"])

st.subheader("High Priority Open Issues")

if high_df.empty:
    st.success("No open high priority issues.")
else:
    st.dataframe(high_df, use_container_width=True)

st.subheader("Release Recommendation")

if health["Health Score"] >= 90:
    st.success("✅ Release is ready for deployment.")
elif health["Health Score"] >= 75:
    st.info("🟢 Release looks healthy. Review remaining items before deployment.")
elif health["Health Score"] >= 60:
    st.warning("🟡 Moderate release risk. Resolve open work before deployment.")
else:
    st.error("🔴 High release risk. Deployment is not recommended.")

st.subheader("Release Summary")
st.info(get_release_summary(df))

with st.expander("View All Jira Issues"):
    st.dataframe(df, use_container_width=True)
