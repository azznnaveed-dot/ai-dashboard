import streamlit as st
import pandas as pd
import plotly.express as px

# Set page title
st.set_page_config(page_title="AI Dashboard", layout="wide")

# Title
st.title("📊 AI-Enhanced Dashboard ✅")
st.subheader("Upload Data & Chat with AI")

# Create two columns
col1, col2 = st.columns([2, 1])

# LEFT COLUMN - Dashboard
with col1:
    st.header("Data Visualization")
    
    # File upload
    uploaded_file = st.file_uploader("Upload CSV file", type="csv")
    
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        st.dataframe(df)
        
        # Simple chart
        if len(df.columns) >= 2:
            st.line_chart(df.iloc[:, 1])

# RIGHT COLUMN - AI Chatbot
with col2:
    st.header("💬 AI Assistant")
    
    user_question = st.text_input("Ask a question about your data:")
    
    if user_question:
        # Mock AI Response (Practice Mode)
        mock_response = f"Based on your data, {user_question.lower()} is an important metric."
        st.info(mock_response)