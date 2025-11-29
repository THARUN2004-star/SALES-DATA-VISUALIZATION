# -*- coding: utf-8 -*-
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

# Load the dataset
@st.cache_data
def load_data(file_name):
    try:
        # Get the directory of the current script
        script_dir = os.path.dirname(os.path.abspath(__file__))
        # Construct the full path to the file
        file_path = os.path.join(script_dir, file_name)
        # Read the CSV file
        df = pd.read_csv(file_path)
        return df
    except FileNotFoundError:
        st.error(f"File '{file_name}' not found in the same directory as the script.")
        return None
    except Exception as e:
        st.error(f"An error occurred while loading the file: {str(e)}")
        return None

# Main Streamlit App
def main():
    st.title("Sales Data Analysis")

    # File name
    file_name = "sales_data_sample.csv"

    # Load data
    df = load_data(file_name)

    # If the data is successfully loaded
    if df is not None:
        st.success(f"File '{file_name}' loaded successfully!")

        # Display the first few rows of the dataset
        st.subheader("Dataset Preview")
        st.dataframe(df.head())

        # Basic Statistics
        st.subheader("Basic Statistics")
        st.write(df.describe())

        # Distribution of Sales
        st.subheader("Distribution of Sales")
        if "SALES" in df.columns:
            try:
                fig, ax = plt.subplots(figsize=(10, 6))
                sns.histplot(df["SALES"], bins=30, kde=True, color="blue", ax=ax)
                ax.set_title("Distribution of Sales")
                ax.set_xlabel("Sales")
                ax.set_ylabel("Frequency")
                st.pyplot(fig)
            except Exception as e:
                st.warning(f"Error plotting Sales Distribution: {str(e)}")
        else:
            st.warning("Column 'SALES' not found in the dataset.")

        # Sales by Product Line
        st.subheader("Sales by Product Line")
        if "PRODUCTLINE" in df.columns and "SALES" in df.columns:
            try:
                fig, ax = plt.subplots(figsize=(10, 6))
                sns.boxplot(x="PRODUCTLINE", y="SALES", data=df, ax=ax)
                ax.set_title("Sales by Product Line")
                ax.set_xlabel("Product Line")
                ax.set_ylabel("Sales")
                plt.xticks(rotation=45)
                st.pyplot(fig)
            except Exception as e:
                st.warning(f"Error plotting Sales by Product Line: {str(e)}")
        else:
            st.warning("Columns 'PRODUCTLINE' and/or 'SALES' not found in the dataset.")

        # Sales Over Time
        st.subheader("Sales Over Time")
        if "ORDERDATE" in df.columns and "SALES" in df.columns:
            try:
                df["ORDERDATE"] = pd.to_datetime(df["ORDERDATE"], errors="coerce")
                df.sort_values("ORDERDATE", inplace=True)
                df_grouped = df.groupby("ORDERDATE").sum()
                fig, ax = plt.subplots(figsize=(12, 6))
                ax.plot(df_grouped.index, df_grouped["SALES"], marker="o", color="green")
                ax.set_title("Sales Over Time")
                ax.set_xlabel("Order Date")
                ax.set_ylabel("Total Sales")
                ax.grid(True)
                st.pyplot(fig)
            except Exception as e:
                st.warning(f"Error plotting Sales Over Time: {str(e)}")
        else:
            st.warning("Columns 'ORDERDATE' and/or 'SALES' not found in the dataset.")

        # Sales by Country
        st.subheader("Sales by Country")
        if "COUNTRY" in df.columns and "SALES" in df.columns:
            try:
                country_sales = df.groupby("COUNTRY")["SALES"].sum().sort_values(ascending=False)
                fig, ax = plt.subplots(figsize=(12, 6))
                country_sales.plot(
                    kind="pie",
                    autopct="%1.1f%%",
                    startangle=140,
                    colors=sns.color_palette("pastel"),
                    ax=ax,
                )
                ax.set_title("Sales by Country")
                ax.set_ylabel("")  # Hide default y-axis label for pie chart
                st.pyplot(fig)
            except Exception as e:
                st.warning(f"Error plotting Sales by Country: {str(e)}")
        else:
            st.warning("Columns 'COUNTRY' and/or 'SALES' not found in the dataset.")

    else:
        st.warning("No data available to analyze.")

if __name__ == "__main__":
    main()
