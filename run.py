# -*- coding: utf-8 -*-
"""
Created on Sun Feb  1 20:02:53 2026

@author: Tumi
"""

import subprocess

#file = "test.py"

file = "profile_researcher.py"



subprocess.Popen(
    ["streamlit", "run", file], shell=True
)