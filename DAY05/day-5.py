# pip install pytest
# python -m pytest test_code1.py {enter}
# python -m pytest {enter} <==

# file: app.py                    file: test_app.py
# ----------------                ---------------------
#                                 import pytest
#                                 import app
# def get_operation(url):         def test_demo1():
#       ....                              ... app.get_operation()
# ---------------------
#

# import <module>
# <module>.Member
#             |->variable,function,class...

# <or>
# from <module> import Member(s)
# |->python keyword

import os
os.getcwd()
os.listdir()
from os import getcwd
getcwd()

# file: app.py                    file: test_app.py
# ----------------                ---------------------
#                                 import pytest
#                                 from app import get_operation
# def get_operation(url):         def test_demo1():
#       ....                              ... get_operation()
# ---------------------
#
#                                from app import *
#  


# Regular expression
# -----------------------
# Search
# Substitute
# Split
# --------// regx operations
# in python -> re module
#
# Search ->  re.search() -> re.search('pattern_str','input_str',re.I) -> <object>/None
#            re.findall() ->re.findall('pattern_str','input_str',re.I)-> List/[]
#
# Substitute -> re.sub() -> re.sub('pattern_str','replacement_str','input_str',re.I) -> modified_str
#
# Split -> re.split() -> re.split('pattern_str','input_str',re.I) -> List
