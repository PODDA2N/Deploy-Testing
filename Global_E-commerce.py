#!/usr/bin/env python
# coding: utf-8

# In[1]:


import streamlit as st
import pandas as pd


# In[2]:


data = pd.read_csv("E:\Data Analyst Coding\Machine Learning Project Internship\online_retail.csv")
data


# In[3]:


st.dataframe(data.head())


# In[ ]:




