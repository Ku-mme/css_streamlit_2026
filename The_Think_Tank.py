# -*- coding: utf-8 -*-
"""
Created on Wed Jan 28 13:59:49 2026

@author: Robotics-006
"""

string3 = "bAxetom$$Ukr iSpEnL@aDOhquYC I!wFMeZ"

def isVowel(test):
    vowels = ['a']
    vowel = test.replace(" ", "").replace("$", "").replace("@","").replace("!","")
    print(vowel)
    count = 0
    for letter in vowel:
        if letter in vowel:
            count += 1
        
    return count
    
        
print(isVowel(string3))
