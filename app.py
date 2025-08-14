import streamlit as st 
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt 
import io

st.set_page_config(
    page_title="📊 YouTube Data Analyzer",
    page_icon="📺",
    layout="wide",
    initial_sidebar_state="expanded"
)
st.markdown(
    """
    <style>
        .title{
            font-size:40px;
            font-weight:700;
            color:#FF4B4B;
    }
    .subtitle{
        font-size:20px;
        color:#6c757d;
        margin-bottom:30px
    }
    </style>
    <div class="title">📺 YouTube Channel Data Analyzer</div>
    <div class="subtitle">Visualize , Filter, and track your channel's performance over time.</div>
    """,
    unsafe_allow_html=True
)


df=pd.read_csv('/Users/nandinimishra/Documents/pythonprojects/cleaned_youtube_data.csv')
st.write("columns are:",df.columns.tolist())

st.title("🎥 YouTube Video Analyzer")

st.subheader("📈 Channel Summary")

summary ={
    "Total Videos": len(df),
    "Total Views": df['Views'].sum(),
    "Total Likes": df['Likes'].sum(),
    "Total Comments": df['Comments'].sum(),
    "Average Views": round(df['Views'].mean(),2),
    "Average Likes": round(df['Likes'].mean(),2),
    "Average Comments": round(df['Comments'].mean(),2),
}
st.write(summary)

st.subheader("🔥 Top 10 Videos by Views")
top_views = df.sort_values(by='Views',ascending=False).head(10)
st.dataframe(top_views[['Title','Views']])

st.subheader("❤️ Top 10 Videos by Likes")
top_likes=df.sort_values(by='Likes',ascending=False).head(10)
st.dataframe(top_likes[['Title','Likes']])

st.subheader("💬 Top 10 Videos by Comments")
top_comments=df.sort_values(by='Comments',ascending=False).head(10)
st.dataframe(top_comments[['Title','Comments']])

#most engaging videos:-
st.subheader("🚀 Top 10 Most Engaging Videos")
df['Engagement Rate']=(df['Likes']+df['Comments'])/df['Views']
df['Engagement Rate']=df['Engagement Rate'].fillna(0)
top_engaging=df.sort_values(by='Engagement Rate',ascending=False).head(10)
st.dataframe(top_engaging[['Title','Views','Likes','Comments','Engagement Rate']])

#correlation heatmap
st.subheader("📊 Correlation Heatmap")
numeric_cols = df.select_dtypes(include=['float64','int64'])
corr = numeric_cols.corr()
fig,ax=plt.subplots(figsize=(8,5))
sns.heatmap(corr,annot=True,cmap="coolwarm",fmt=".2f",ax=ax)
st.pyplot(fig)

#Ensure date column is in datetime format
df['Published_date'] =pd.to_datetime(df['Published_date'])

#Add date filter in sidebar
start_date = st.sidebar.date_input("Start Date",df['Published_date'].min().date())
end_date = st.sidebar.date_input("End Date",df['Published_date'].max().date())

#Filter dataframe based on date selection
mask = (df['Published_date'].dt.date>=start_date) & (df['Published_date'].dt.date<= end_date)
filtered_df=df[mask]

#Display filtered data
st.subheader("📅 Filtered Data Based on Date Range")
st.dataframe(filtered_df)

st.subheader("📅 Monthly Performance Trends")
df['Published_date'] = pd.to_datetime(df['Published_date'],errors='coerce')
df = df.dropna(subset=['Published_date'])

df['Month'] = df['Published_date'].dt.to_period('M').astype(str)

monthly_data = df.groupby('Month')[['Views','Likes','Comments']].sum().reset_index()

st.write("Monthly Data Preview:")
st.dataframe(monthly_data)
st.line_chart(monthly_data.set_index('Month'))
st.write("Shape of monthly_data:", monthly_data.shape)
#st.write(df[['Published_date']].head())

st.subheader("📥 Download Data")
csv_buffer =io.StringIO()
df.to_csv(csv_buffer,index=False)
csv_data=csv_buffer.getvalue()

st.download_button(
    label="Download CSV",
    data=csv_data,
    file_name='youtube_data.csv',
    mime='text/csv'
)
