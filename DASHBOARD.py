import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import re

# Page configuration
st.set_page_config(
    page_title="Global Job Market Analytics",
    page_icon="💼",
    layout="wide"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f2937;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        color: #6b7280;
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f3f4f6;
        padding: 1.5rem;
        border-radius: 0.5rem;
        border-left: 4px solid #3b82f6;
    }
    </style>
""", unsafe_allow_html=True)

def extract_days_ago(post_date):
    """Extract number of days from post date string"""
    match = re.search(r'(\d+)', str(post_date))
    return int(match.group(1)) if match else 7

def get_country(location):
    """Determine country from location string"""
    location = str(location).lower()
    if 'india' in location:
        return 'India'
    elif 'pakistan' in location:
        return 'Pakistan'
    elif 'uk' in location or 'united kingdom' in location:
        return 'UK'
    elif 'canada' in location:
        return 'Canada'
    else:
        return 'USA'

def process_data(df):
    """Process the uploaded dataframe"""
    # Clean column names
    df.columns = df.columns.str.strip()
    
    # Add derived columns
    df['Days_Ago'] = df['Post Date'].apply(extract_days_ago)
    df['Country'] = df['Location'].apply(get_country)
    
    # Create time buckets
    def get_time_bucket(days):
        if days <= 7:
            return '0-7 days'
        elif days <= 14:
            return '8-14 days'
        elif days <= 30:
            return '15-30 days'
        else:
            return '30+ days'
    
    df['Time_Bucket'] = df['Days_Ago'].apply(get_time_bucket)
    
    return df

# Header
st.markdown('<p class="main-header">💼 Global Job Market Analytics</p>', unsafe_allow_html=True)

# File uploader
uploaded_file = st.file_uploader(
    r"C:\Users\sajid\Desktop\mid\03_transformed_linkedin_jobs_global.csv",
    type=['csv'],
    help="CSV file should contain: Job Title, Company, Location, Post Date, City, Category, Experience Level"
)

if uploaded_file is not None:
    # Load and process data
    try:
        df = pd.read_csv(uploaded_file)
        df = process_data(df)
        
        st.markdown(f'<p class="sub-header">Analyzing {len(df)} job postings across multiple global markets</p>', unsafe_allow_html=True)
        st.markdown(f"**Data from:** {uploaded_file.name}")
        
        # Tabs
        tab1, tab2, tab3, tab4, tab5 = st.tabs(["📊 Overview", "🌍 Locations", "🏢 Companies", "📈 Trends", "📋 Categories"])
        
        # ============= OVERVIEW TAB =============
        with tab1:
            # Key Metrics
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric(
                    label="Total Postings",
                    value=len(df),
                    help="Total number of active job opportunities"
                )
            
            with col2:
                st.metric(
                    label="Countries",
                    value=df['Country'].nunique(),
                    help="Number of global markets covered"
                )
            
            with col3:
                top_category = df['Category'].value_counts().iloc[0]
                top_cat_name = df['Category'].value_counts().index[0]
                top_cat_pct = (top_category / len(df) * 100)
                st.metric(
                    label="Top Category",
                    value=top_cat_name,
                    delta=f"{top_cat_pct:.1f}% of all jobs"
                )
            
            with col4:
                fresh_postings = (df['Time_Bucket'] == '0-7 days').sum()
                fresh_pct = (fresh_postings / len(df) * 100)
                st.metric(
                    label="Fresh Postings",
                    value=f"{fresh_pct:.1f}%",
                    delta="Posted in last 7 days"
                )
            
            st.markdown("---")
            
            # Charts
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("Market Distribution")
                country_counts = df['Country'].value_counts().reset_index()
                country_counts.columns = ['Country', 'Count']
                country_counts['Percentage'] = (country_counts['Count'] / len(df) * 100).round(1)
                
                fig = px.pie(
                    country_counts,
                    values='Count',
                    names='Country',
                    title='Job Postings by Country',
                    hole=0.4
                )
                fig.update_traces(textposition='inside', textinfo='label+percent')
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                st.subheader("Experience Level Distribution")
                level_counts = df['Experience Level'].value_counts().reset_index()
                level_counts.columns = ['Level', 'Count']
                
                fig = px.pie(
                    level_counts,
                    values='Count',
                    names='Level',
                    title='Distribution by Experience Level',
                    hole=0.4
                )
                fig.update_traces(textposition='inside', textinfo='label+percent')
                st.plotly_chart(fig, use_container_width=True)
        
        # ============= LOCATIONS TAB =============
        with tab2:
            st.subheader("🌍 Geographic Distribution")
            
            # Top 10 Cities
            st.markdown("#### Top 10 Cities by Job Postings")
            city_counts = df['City'].value_counts().head(10).reset_index()
            city_counts.columns = ['City', 'Count']
            
            fig = px.bar(
                city_counts,
                x='Count',
                y='City',
                orientation='h',
                title='Top 10 Cities',
                color='Count',
                color_continuous_scale='Blues'
            )
            fig.update_layout(yaxis={'categoryorder': 'total ascending'})
            st.plotly_chart(fig, use_container_width=True)
            
            st.markdown("---")
            
            # Country Distribution
            st.markdown("#### Country-wise Distribution")
            country_stats = df['Country'].value_counts().reset_index()
            country_stats.columns = ['Country', 'Count']
            country_stats['Percentage'] = (country_stats['Count'] / len(df) * 100).round(1)
            
            for _, row in country_stats.iterrows():
                col1, col2, col3 = st.columns([2, 6, 1])
                with col1:
                    st.write(f"**{row['Country']}**")
                with col2:
                    st.progress(row['Percentage'] / 100)
                with col3:
                    st.write(f"{row['Count']} ({row['Percentage']}%)")
        
        # ============= COMPANIES TAB =============
        with tab3:
            st.subheader("🏢 Top Hiring Companies")
            
            company_counts = df['Company'].value_counts().head(10).reset_index()
            company_counts.columns = ['Company', 'Count']
            company_counts['Percentage'] = (company_counts['Count'] / len(df) * 100).round(1)
            
            fig = px.bar(
                company_counts,
                x='Count',
                y='Company',
                orientation='h',
                title='Top 10 Companies by Job Postings',
                color='Count',
                color_continuous_scale='Greens',
                text='Count'
            )
            fig.update_layout(yaxis={'categoryorder': 'total ascending'})
            fig.update_traces(textposition='outside')
            st.plotly_chart(fig, use_container_width=True)
            
            # Insight
            top_company = company_counts.iloc[0]
            st.info(f"💡 **Insight:** {top_company['Company']} leads with {top_company['Count']} postings ({top_company['Percentage']}% market share)")
            
            # Full table
            st.markdown("#### Complete Company Rankings")
            st.dataframe(company_counts, use_container_width=True)
        
        # ============= TRENDS TAB =============
        with tab4:
            st.subheader("📈 Hiring Velocity - Posting Recency")
            
            # Time bucket analysis
            time_bucket_order = ['0-7 days', '8-14 days', '15-30 days', '30+ days']
            time_counts = df['Time_Bucket'].value_counts().reindex(time_bucket_order, fill_value=0).reset_index()
            time_counts.columns = ['Period', 'Count']
            time_counts['Percentage'] = (time_counts['Count'] / len(df) * 100).round(1)
            
            fig = px.bar(
                time_counts,
                x='Period',
                y='Count',
                title='Job Postings by Recency',
                color='Count',
                color_continuous_scale='Oranges',
                text='Count'
            )
            fig.update_traces(textposition='outside')
            st.plotly_chart(fig, use_container_width=True)
            
            # Market activity indicator
            fresh_pct = time_counts.iloc[0]['Percentage']
            if fresh_pct > 50:
                market_status = "🔥 Market is BOOMING!"
                status_color = "success"
            elif fresh_pct > 30:
                market_status = "📊 Strong market activity"
                status_color = "info"
            else:
                market_status = "📉 Moderate activity"
                status_color = "warning"
            
            st.markdown(f"**Market Activity:** {fresh_pct}% of postings are fresh (last 7 days) - {market_status}")
            
            st.markdown("---")
            
            # Recency breakdown cards
            st.markdown("#### Recency Breakdown")
            cols = st.columns(4)
            for i, (_, row) in enumerate(time_counts.iterrows()):
                with cols[i]:
                    st.metric(
                        label=row['Period'],
                        value=row['Count'],
                        delta=f"{row['Percentage']}%"
                    )
        
        # ============= CATEGORIES TAB =============
        with tab5:
            st.subheader("📋 Job Category Distribution")
            
            category_counts = df['Category'].value_counts().reset_index()
            category_counts.columns = ['Category', 'Count']
            category_counts['Percentage'] = (category_counts['Count'] / len(df) * 100).round(1)
            
            fig = px.bar(
                category_counts,
                x='Category',
                y='Count',
                title='Job Postings by Category',
                color='Count',
                color_continuous_scale='Purples',
                text='Count'
            )
            fig.update_layout(xaxis={'tickangle': -45})
            fig.update_traces(textposition='outside')
            st.plotly_chart(fig, use_container_width=True)
            
            st.markdown("---")
            
            # Category rankings
            st.markdown("#### Category Rankings")
            for idx, row in category_counts.iterrows():
                col1, col2, col3 = st.columns([1, 6, 2])
                with col1:
                    st.markdown(f"**#{idx + 1}**")
                with col2:
                    st.markdown(f"**{row['Category']}**")
                with col3:
                    st.markdown(f"{row['Count']} jobs ({row['Percentage']}%)")
        
        # Footer
        st.markdown("---")
        st.markdown(f"<p style='text-align: center; color: #6b7280; font-size: 0.875rem;'>Dashboard analyzing {len(df)} job postings • Last updated: December 2025</p>", unsafe_allow_html=True)
    
    except Exception as e:
        st.error(f"Error processing file: {str(e)}")
        st.info("Please ensure your CSV has the following columns: Job Title, Company, Location, Post Date, City, Category, Experience Level")

else:
    # Welcome screen
    st.markdown('<p class="sub-header">Upload your CSV file to start analyzing job market data</p>', unsafe_allow_html=True)
    
    st.info("""
    📋 **Required CSV Columns:**
    - Job Title
    - Company
    - Location
    - Post Date
    - City
    - Category
    - Experience Level
    """)
    
    # Sample data display
    with st.expander("📊 See what insights you'll get"):
        st.markdown("""
        This dashboard will provide:
        - **Overview**: Key metrics and market distribution
        - **Locations**: Geographic analysis by city and country
        - **Companies**: Top hiring companies and market share
        - **Trends**: Hiring velocity and posting recency
        - **Categories**: Job category distribution and rankings
        """)