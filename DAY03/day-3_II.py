# Task-1
# ----------
# 1. Create an empty dict
# 2. Read network.cfg file line by line
# 3. Store key=value pairs in a dictionary
# 4. Update and add new values
# 5. Display updated dictionary
# 6. Create new_networks.cfg
# 7. Write updated data to the file

import pprint

# Empty dictionary
networks = {}

# Read network.cfg
with open(r"C:\Users\Admin\Documents\training\DAY03\networks.cfg", "r") as fobj:
    for line in fobj:
        line = line.strip()

        # Skip blank lines
        if not line:
            continue

        key, value = line.split("=")
        networks[key] = value

print("Original Configuration:")
pprint.pprint(networks)

# Update existing values
networks["onboot"] = "true"
networks["bootproto"] = "static"

# Add new values
networks["IPADDR"] = "10.20.30.40"
networks["PREFIX"] = "24"
networks["DOMAIN"] = "example.com"
networks["DNS1"] = "122.344.55.55"
networks["DNS2"] = "333.444.23.44"

print("\nUpdated Configuration:")
pprint.pprint(networks)

# Write updated dictionary to a new file
with open(r"C:\Users\Admin\Documents\training\DAY03\new_networks.cfg", "w") as wobj:
    for key, value in networks.items():
        wobj.write(f"{key}={value}\n")

print("\nData successfully written to new_networks.cfg")

def f1():
  networks = {}
  return networks

def f2(networks):
  with open(r"C:\Users\Admin\Documents\training\DAY03\networks.cfg",'r') as fobj:
    for var in fobj.readlines():
      var = var.strip()
      K,V = var.split('=')
      networks[K] = V
  return networks

def f3(networks):
  for var in networks:
    print(f'{var} - {networks[var]}') # display key-value

def f4(networks):
  networks['onboot'] = 'true'
  networks['bootproto'] = 'static'
  networks['IPADDR'] = '10.20.30.40'
  networks['PREFIX'] = 24
  networks['DOMAIN'] = 'example.com'
  networks['DNS1'] = '122.344.55.55'
  networks['DNS2'] = '333.444.23.44'
  return networks

def f5(networks):
  with open(r"C:\Users\Admin\Documents\training\DAY03\new_networks.cfg",'w') as wobj:
    for var in networks:
      wobj.write(f'{var}={networks[var]}\n') # writing updated dict to configFile


empty_networks = f1()
file_networks = f2(empty_networks)
f3(file_networks)
updated_networks = f4(file_networks)
print('\n Updated dict details:-')
f3(updated_networks) # calling again with different params
f5(updated_networks)


