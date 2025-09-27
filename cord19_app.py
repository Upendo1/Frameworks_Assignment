# Part 4: Streamlit Application
# 7 Build a simple Streamlit app

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

sns.set(style="whitegrid")

# ------------------------------
# Load & prepare data
# ------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("metadata.csv", low_memory=False)
    
    # Handle missing values
    df["title"] = df["title"].fillna("Unknown")
    df["abstract"] = df["abstract"].fillna("Unknown")
    df["journal"] = df["journal"].fillna("Unknown")
    df["authors"] = df["authors"].fillna("Unknown")
    
    # Convert publish_time to datetime
    df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
    df["publish_year"] = df["publish_time"].dt.year
    
    # Abstract word count
    df["abstract_word_count"] = df["abstract"].apply(lambda x: len(str(x).split()))
    
    return df

# ------------------------------
# Main app
# ------------------------------
def main():
    st.title("CORD-19 Data Explorer")
    st.write("📊 Interactive exploration of COVID-19 research papers")

    # Load dataset
    df_cleaned = load_data()

    # Sidebar filters
    st.sidebar.header("Filters")

    # Year range slider
    min_year = int(df_cleaned["publish_year"].min())
    max_year = int(df_cleaned["publish_year"].max())
    year_range = st.sidebar.slider("Select year range", min_year, max_year, (2019, max_year))

    # Journal dropdown
    journals = df_cleaned["journal"].value_counts().head(20).index.tolist()
    selected_journal = st.sidebar.selectbox("Select a journal (optional)", ["All"] + journals)

    # Apply filters
    filtered = df_cleaned[
        (df_cleaned["publish_year"] >= year_range[0]) &
        (df_cleaned["publish_year"] <= year_range[1])
    ]
    if selected_journal != "All":
        filtered = filtered[filtered["journal"] == selected_journal]

    # Show sample of data
    st.subheader("Sample of Data")
    st.dataframe(filtered[["title", "journal", "publish_year", "abstract"]].head(20))

    # ------------------------------
    # Visualizations
    # ------------------------------
    # 1 — Publications over time
    st.subheader("Publications Over Time")
    papers_per_year = filtered["publish_year"].value_counts().sort_index()
    fig1, ax1 = plt.subplots(figsize=(10,6))
    papers_per_year.plot(kind="bar", color="skyblue", ax=ax1)
    ax1.set_title("Number of Publications", fontsize=16)
    ax1.set_xlabel("Year")
    ax1.set_ylabel("Number of Papers")
    st.pyplot(fig1)

    # 2 — Top publishing journals
    st.subheader("Top 10 Journals Publishing COVID-19 Research")
    top_journals = filtered["journal"].value_counts().head(10)
    fig2, ax2 = plt.subplots(figsize=(10,6))
    sns.barplot(x=top_journals.values, y=top_journals.index, palette="viridis", ax=ax2)
    ax2.set_title("Top 10 Journals", fontsize=16)
    ax2.set_xlabel("Number of Papers")
    ax2.set_ylabel("Journal")
    st.pyplot(fig2)

    # 3 — Word cloud of titles
    st.subheader("Word Cloud of Paper Titles")
    all_titles = " ".join(filtered["title"].dropna().astype(str))
    wordcloud = WordCloud(width=800, height=400, background_color="white").generate(all_titles)
    fig3, ax3 = plt.subplots(figsize=(15,7))
    ax3.imshow(wordcloud, interpolation="bilinear")
    ax3.axis("off")
    st.pyplot(fig3)

    # 4 — Paper counts by source
    st.subheader("Number of Papers by Source")
    source_counts = filtered["source_x"].value_counts().head(15)
    fig4, ax4 = plt.subplots(figsize=(10,8))
    sns.barplot(x=source_counts.values, y=source_counts.index, palette="pastel", ax=ax4)
    ax4.set_title("Top Sources", fontsize=16)
    ax4.set_xlabel("Number of Papers")
    ax4.set_ylabel("Source")
    st.pyplot(fig4)

# ------------------------------
if __name__ == "__main__":
    main()
