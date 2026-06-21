import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(
    page_title="Agency Performance Dashboard",
    page_icon="📊",
    layout="wide"
)

# Title

st.title("📊 Insurance Agency Performance Dashboard")

st.write(
    "Interactive dashboard for identifying top and bottom performing agencies."
)

# Load data

@st.cache_data
def load_data():
    return pd.read_csv("finalapi.csv")

df = load_data()

# Data cleaning

df = df.drop_duplicates()

df = df.dropna(
    subset=[
        'AGENCY_ID',
        'PROD_LINE',
        'WRTN_PREM_AMT'
    ]
)

# Sidebar filters

st.sidebar.header("Filters")

product_lines = sorted(
    df['PROD_LINE'].unique()
)

selected_product = st.sidebar.selectbox(
    "Select Product Line",
    ['All'] + list(product_lines)
)

top_n = st.sidebar.slider(
    "Top Agencies",
    5,
    20,
    10
)

if selected_product != 'All':
    filtered_df = df[
        df['PROD_LINE'] == selected_product
    ]
else:
    filtered_df = df

# KPI cards

total_agencies = filtered_df[
    'AGENCY_ID'
].nunique()

total_products = filtered_df[
    'PROD_LINE'
].nunique()

total_premium = filtered_df[
    'WRTN_PREM_AMT'
].sum()

avg_premium = filtered_df[
    'WRTN_PREM_AMT'
].mean()

c1,c2,c3,c4 = st.columns(4)

c1.metric(
    "Total Agencies",
    total_agencies
)

c2.metric(
    "Product Lines",
    total_products
)

c3.metric(
    "Total Premium",
    f"${total_premium:,.0f}"
)

c4.metric(
    "Average Premium",
    f"${avg_premium:,.0f}"
)

# Agency ranking

agency_rank = (
    filtered_df
    .groupby('AGENCY_ID')
    .agg(
        Total_Performance=(
            'WRTN_PREM_AMT',
            'sum'
        ),

        Average_Performance=(
            'WRTN_PREM_AMT',
            'mean'
        ),

        Record_Count=(
            'WRTN_PREM_AMT',
            'count'
        )
    )
    .reset_index()
)

agency_rank = agency_rank.sort_values(
    by='Total_Performance',
    ascending=False
)

# Top 10

top10 = agency_rank.head(top_n)

st.subheader("🏆 Top Agencies")

fig, ax = plt.subplots(
    figsize=(12,6)
)

sns.barplot(
    data=top10,
    x='AGENCY_ID',
    y='Total_Performance',
    ax=ax
)

ax.set_title(
    'Top Performing Agencies'
)

ax.set_xlabel(
    'Agency ID'
)

ax.set_ylabel(
    'Premium Amount'
)

plt.xticks(rotation=45)

st.pyplot(fig)

# Bottom 10

bottom10 = agency_rank.tail(top_n)

st.subheader("📉 Bottom Agencies")

fig2, ax2 = plt.subplots(
    figsize=(12,6)
)

sns.barplot(
    data=bottom10,
    x='AGENCY_ID',
    y='Total_Performance',
    ax=ax2
)

ax2.set_title(
    'Bottom Performing Agencies'
)

ax2.set_xlabel(
    'Agency ID'
)

ax2.set_ylabel(
    'Premium Amount'
)

plt.xticks(rotation=45)

st.pyplot(fig2)

# Product line analysis

st.subheader("📦 Product Line Analysis")

product_analysis = (
    filtered_df
    .groupby('PROD_LINE')
    ['WRTN_PREM_AMT']
    .sum()
    .sort_values(
        ascending=False
    )
)

fig3, ax3 = plt.subplots(
    figsize=(12,6)
)

product_analysis.plot(
    kind='bar',
    ax=ax3
)

ax3.set_title(
    'Premium by Product Line'
)

ax3.set_xlabel(
    'Product Line'
)

ax3.set_ylabel(
    'Premium'
)

plt.xticks(rotation=45)

st.pyplot(fig3)

# Insights

st.subheader("📌 Key Insights")

st.write(
"""
1. WRTN_PREM_AMT was used as the performance metric.

2. Agencies were ranked according to premium generation.

3. Product line selection influences performance.

4. Dashboard enables quick identification of high and low performers.
"""
)