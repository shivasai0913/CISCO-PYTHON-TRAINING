import re
re.search('sales','101,raj,sales,pune')
re.findall('sales','101,raj,sales,pune')
re.sub('sales','marketing','101,raj,sales,pune')
re.split(',','101,raj,sales,pune')
if re.search('prod','101,raj,sales,pune'):
  print('Yes - Given pattern is Matched')
else:
  print('Sorry - Given pattern is not-matched')

# re.search() returns a match object if the pattern is found, otherwise None
# re.findall() returns a list of all non-overlapping matches of the pattern in the string
# re.sub() returns the modified string after replacing the pattern with the replacement string
# re.split() returns a list of substrings obtained by splitting the input string at each occurrence of the pattern
# re.I is a flag for case-insensitive matching

# Example usage:-------------->>>>>>>>>

re.search('SALES','101,raj,sales,pune')

re.search('SALES','101,raj,sales,pune',re.I)

re.search('sales','101,raj,sales,pune,sales,sales,sales')

re.findall('sales','101,raj,sales,pune,sales,sales,sales')

re.sub('sales','marketing','101,raj,sales,pune,sales,sales,sales')

re.split(',','101,raj,sales,pune,sales,sales,sales')

# Regx chars
# ------------
# 1. Basic Regular Expression (BRE) - Single pattern
# --------------------------------------------------------
#   ^  $  ^pattern$  ^$ . .* [] ^[] []$  [^]

# ^  ->  ^pattern
# $  ->   pattern$
#  ^pattern$ --> pattern only
#
# 2. Extended Regular Expression (ERE) - Multiple pattern
#   | ()  +  {}
#
# Regx chars
# ------------
# 1. Basic Regular Expression (BRE) - Single pattern
# --------------------------------------------------------
#   ^  $  ^pattern$  ^$ . .* [] ^[] []$  [^]

# ^  ->  ^pattern
# $  ->   pattern$
#  ^pattern$ --> pattern only
#  ^$ ---> empty line
#  . ---> Any Single Char
#  .* ---> List of ALL

#  [] -> SingleChar

#  [Aa]run --> Arun arun //OK

#  [Aavk][rR]un
#  -------------//4chars
#  Arun ARun vrun vRun krun kRun
#  --------------------------------//OK

# [a-z] - match any lowercase chars
# [A-Z] - match any uppercase chars
# [a-zA-Z] - match any alpha
# [0-9] - match any digits  <or>  \d
# [a-zA-Z0-9] - match any alpha numbers <or> \w

# ^[A-Za-z].*[0-9]$
# ---------------------

# 2. Extended Regular Expression (ERE) - Multiple pattern
#   | ()  +  {}
# |  ->  Alternation (OR)
# () ->  Grouping
# +  ->  One or more occurrences of the preceding element
# {} ->  Exact number of occurrences of the preceding element

# ?  ->  Zero or one occurrence of the preceding element
# *  ->  Zero or more occurrences of the preceding element
# .  ->  Matches any single character except newline
# [] ->  Matches any single character within the brackets
# [^] ->  Matches any single character not within the brackets
# \  ->  Escapes special characters or signals a special sequence

# Examples of using ^ and $ anchors in regular expressions

re.search('^sales','101,raj,sales,pune')
# This will not match because the string does not start with 'sales'

re.search('^l','list of sales emps')
# This will match because the string starts with 'l'

re.search('sales$','asfasdfsfasfsfsadfasdfassfasfs sales')
# This will match because the string ends with 'sales'

re.search('^sales$','sales')
# This will match because the string is exactly 'sales'

re.search('sales$','asfasdfsfasfsfsadfasdfassfasfs sales,')
# This will not match because the string does not end with 'sales'

# --------------------->>>--------------------->>>---------------------->>>---------------------

# '''
# >>> files = ['a.html','demo.c','app.py','service.py','ab.c']
# >>>
# >>> import re
# >>> for var in files:
# ...    if re.search('py$',var):
# ...       print(var)
# ...
# app.py
# service.py
# >>> for var in os.listdir('.'):
# ...    if re.search('pdf$',var):
# ...       print(var)
# ...
# attention.pdf
# Img-Activitypage.pdf
# nmcli_examples.pdf
# >>>
# '''

s = 'langchain is a genai development framework'
re.findall('....$',s)
# This will match the last 4 characters of the string 'framework' -> 'work'

re.findall('...dev...',s) #   <CHAR><CHAR><CHAR><dev><CHAR><CHAR><CHAR>
# This will match 'genai de' because it has 3 characters before 'dev' and 3 characters after 'dev'

re.findall('dev.*',s)
# This will match 'development framework' because 'dev' is followed by any number of characters until the end of the string

