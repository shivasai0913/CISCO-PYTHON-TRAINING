# task-1
# WAP 
#  -> read a port number from <STDIN>
#  -> Test inout port number range is 5001-5999
#                     ->initialize app name is CRM
#  initialize app name is DEMOAPP
#      -> display app and running port
# port = int(input("Enter port number: "))
# if 5001 <= port <= 5999:
#     app_name = "CRM"
# else:
#     app_name = "DEMOAPP"

# print(f"App: {app_name}, Running Port: {port}")
# -----------------------------------------------------------
# task-2
# WAP 
#  -> read a login name from <STDIN>
#  -> test input login user is root or admin
#  ->
#  ->read aport number and initialize app details
#  -> display message as u r not an admin if login user is not admin
# login_user = input("Enter login user: ")
# if login_user not in ["root", "admin"]:
#     print("You are not an admin")

# port = int(input("Enter port number: "))
# if 5001 <= port <= 5999:
#     app_name = "CRM"
# else:
#     app_name = "DEMOAPP"

# print(f"App: {app_name}, Running Port: {port}")
# -----------------------------------------------------------------------------------
# task -3
# write a python program:
# read a shell name from <STDIN>
# test input shell name is bash - initialize shell profile details
#         |->initialize config filename /etc/bashrc
# test input shell name is ksh - initialize shell profile file /etc/kshrc
# test input shell name is csh - initialize shell profile file /etc/cshrc
# |
# default shell name is /bin/nologin  profile file /etc/profile
#
# display - shell name and profile name
# shell_name = input("Enter shell name: ")
# if shell_name == "bash":
#     profile_file = "/etc/bashrc"
# elif shell_name == "ksh":
#     profile_file = "/etc/kshrc"
# elif shell_name == "csh":
#     profile_file = "/etc/cshrc"
# else:
#     shell_name = "/bin/nologin"
#     profile_file = "/etc/profile"

# print(f"Shell: {shell_name}, Profile File: {profile_file}")

# # Task -4
# ----
# Write a python program use while loop
#  - initialize a pin Number (ex: pin = 1234)
#  - read a pin Number from <STDIN>
#  - test with input pin and existing pin ->Break ->Success
#
#  - if all 3 attempts are failed - pin is blocked
# pin = 1234
# attempts = 0
# while attempts < 3:
#     input_pin = int(input("Enter pin: "))
#     if input_pin == pin:
#         print("Success")
#         break
#     else:
#         attempts += 1
#         print("Incorrect pin")
# else:
#     print("Pin is blocked")
# ----------------------`   7-------------------------
# Given string S = '123456789'
# Calculate sum of the S values (or) sum of digits
S = '123456789'
sum = 0
for var in S:
    sum += int(var)

print(f"Sum of digits: {sum}")
