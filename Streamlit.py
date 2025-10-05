import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

''' perc_heads = st.number_input(label = 'Chance of Coins Landing on Heads', min_value = 0.0, max_value = 1.0, value = .5)
st.text_input(label = 'Number of Coins', value = '10')
binom_dist=np.random.binomial(10, perc_heads, size=1000)
list_of_means=[]
for i in range(1000):
    list_of_means.append(np.mean(np.random.choice(binom_dist, size=30).mean()))
st.title("Binomial Distribution and Central Limit Theorem")
fig, ax = plt.subplots()
ax=plt.hist(list_of_means, bins=30, density=True, alpha=0.6, color='g')
# other plotting actions...
st.pyplot(fig) '''



df=st.file_uploader("Upload your CSV file", type=["csv"])
if df is not None:  
    df=pd.read_csv(df)
    st.write("# Ticket Dashboard")
    st.write(df.head())
else:
   df=pd.read_csv("C:/Users/dhAmo~/Downloads\df (2).csv")
    
st.write("# Ticket Dashboard")
st.write(df.head())


tickets=st.selectbox(label='Select a Assignee ', options=df['Assigned to'].unique())
version=st.selectbox(label='Version ', options=df['Fix Version/s'].unique())
Issue_type=st.selectbox(label='Version ', options=df['Issue Type'].unique())
Business_Process=st.selectbox(label='Version ', options=df['Buisness Process'].unique())

st.write("## Filtered Tickets")
Assigned_df=df[(df['Assigned to']==tickets) & (df['Fix Version/s']==version) & (df['Issue Type']==Issue_type) & (df['Buisness Process']==Business_Process)]
st.write(Assigned_df)

st.write("## Ticket Status Count")
st.write(Assigned_df['Status'].value_counts())

overall = df.groupby(['Assigned to', 'Fix Version/s', 'Issue Type', 'Buisness Process']).size().reset_index(name='Count')
st.write("## Overall Ticket Count")
st.write(overall)





