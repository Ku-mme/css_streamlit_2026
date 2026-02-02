# -*- coding: utf-8 -*-
"""
Created on Mon Feb  2 09:07:22 2026

@author: Tumi
"""

import streamlit as st
import pandas as pd
import numpy as np

# Page config
st.set_page_config(
    page_title="Research Profile",
    layout="wide"
)

# Main title
st.markdown("## Keitumetse Mahlase")
st.markdown("### *Information Technology & Cybersecurity Expert*")

st.write("")

# Top section: image + details
col1, col2 = st.columns([1, 2])

with col1:
    st.image(
        "cyber.jpg",
        width=220
    )

with col2:
    st.write("📍 **Institution:** North- West University")
    st.write("📌 **Location:** Vanderbijilpark, Gauteng, South Africa")
    st.write("✉️ **Email:** keitumetsetumi192@gmail.com")
    

    stat1, stat2, stat3 = st.columns(3)
    stat1.metric("Publications", "85")
    stat2.metric("Citations", "25,400")
    stat3.metric("H-Index", "40")

st.divider()

# Research focus and projects
left, right = st.columns(2)

with left:
    st.subheader("Research Focus")
    st.write("- Cybersecurity & Threat Analysis")
    st.write("- Network Security")
    st.write("- AI in Cyber Defense")

with right:
    st.subheader("Current Projects")
    st.write("**AI-Powered Threat Detection**")
    st.write("Building AI-based systems for detecting cyber threats.")
    st.write("")
    st.write("**Securing IoT Devices**")
    st.write("Developing security solutions for Internet of Things.")

st.divider()

# Publications and collaborators
pubs, collabs = st.columns([2, 1])

with pubs:
    st.subheader("Key Publications")
    st.write("1. *AI in Cybersecurity: The Future of Threat Detection* — IEEE Security & Privacy, 2022")
    st.write("2. *Securing the Internet of Things: Challenges and Solutions* — ACM Computing Surveys, 2020")
    st.write("3. *Network Intrusion Detection with Machine Learning* — Journal of Cybersecurity, 2018")

with collabs:
    st.subheader("Collaborators")
    st.write("**Dr. Anna Morales**")
    st.caption("Data Scientist")
    st.write("")
    st.write("**Dr. Michael Zhang**")
    st.caption("Cybersecurity Specialist")
    st.write("")
    st.write("**Dr. Robert Kim**")
    st.caption("Cryptography Expert")

st.divider()

# Certifications
st.subheader("Certifications & Honors")
st.write("✔ CISSP Certified")
st.write("✔ CEH Certified")
st.write("✔ Security+ Certified")
st.write("✔ Best Paper Award — IEEE Cybersecurity Conference (2021)")
