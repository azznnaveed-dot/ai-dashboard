import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="AI Dashboard", layout="wide")

st.title("📊 AI-Enhanced Dashboard")
st.subheader("Upload Data & Get AI Insights")

col1, col2 = st.columns([2, 1])

with col1:
    st.header("📈 Data Visualization")
    uploaded_file = st.file_uploader("Upload CSV", type="csv")
    
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        
        # Show data
        st.subheader("Data Preview")
        st.dataframe(df, use_container_width=True)
        
        # Statistics
        st.subheader("📊 Quick Stats")
        col_a, col_b, col_c = st.columns(3)
        col_a.metric("Rows", len(df))
        col_b.metric("Columns", len(df.columns))
        col_c.metric("Missing Values", df.isnull().sum().sum())
        
        # Charts
        if len(df.columns) >= 2:
            st.subheader("Charts")
            
            # Line chart
            #fig_line = px.line(df, y=df.columns[1], title="Trend Analysis")
            #fig_line = px.line(df, x=df.columns[0], y=df.columns[1], title="Trend Analysis")
            #st.plotly_chart(fig_line, use_container_width=True)
            #fig_line = px.line(df, x=df.columns[0], y=df.columns[1], title="Trend Analysis")
            
            # Bar chart
            # fig_bar = px.bar(df, y=df.columns[1], title="Values")
            #fig_bar = px.bar(df, x=df.columns[0], y=df.columns[1], title="Values")
            #st.plotly_chart(fig_bar, use_container_width=True)
            #fig_bar = px.bar(df, x=df.columns[0], y=df.columns[1], title="Values")
            x_col = st.selectbox("Select X-axis", df.columns)
            y_col = st.selectbox("Select Y-axis", df.columns)

            fig_line = px.line(df, x=x_col, y=y_col, title="Trend Analysis")
            st.plotly_chart(fig_line, use_container_width=True)
 
            fig_bar = px.bar(df, x=x_col, y=y_col, title="Trend Analysis")
            st.plotly_chart(fig_bar, use_container_width=True)


with col2:
    st.header("💬 AI Assistant")
    
    user_question = st.text_input("Ask about your data:")
    
    if user_question:
        mock_response = f"Based on analysis: {user_question.lower()} shows important patterns in your dataset."
        st.success(mock_response)
        
    st.info("💡 Tip: Upload CSV to see charts")