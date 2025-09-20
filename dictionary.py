# my_dict={
#     "key1":"value1",
#     "key2":"value2",
#     "key3":"value3",
#     "key4":"value4"
# }
# print(my_dict)
# #creating dictionary:
# Biodata={
#     "name":"archana",
#     "RollNO":34,
#     "Branch":"CSC",
#     "Place":"Hyderabad"
# }
# print(Biodata)
# #dictionary using constructor
# Biodata1=dict(name="archana",Rollno=34,branch="CSC")
# print(Biodata1)
# #empty dictionary
# e_D={}
# print(e_D)
# #accessing the dictionary
# Biodata={
#     "name":"archana",
#     "RollNO":34,
#     "Branch":"CSC",
#     "Place":"Hyderabad"
# }
# print(Biodata["name"])
# print(Biodata["RollNO"])
# print(Biodata["Branch"])
# print(Biodata["Place"])
# #using get()method:
# print(Biodata.get("name"))
# print(Biodata.get("RollNO"))
# print(Biodata.get("Place"))
# #adding and updating
# # updating 
# Biodata={
#     "name":"archana",
#     "RollNO":34,
#     "Branch":"CSC",
#     "Place":"Hyderabad"
# }
# Biodata["Branch"]="CSD"
# print(Biodata)
# Biodata["role"]="software developer"
# print(Biodata) 
# #removing the elements:
# #pop,popitem,clear ,delete
# #pop
# Biodata={
#     "name":"archana",
#     "RollNO":34,
#     "blood group":"O+",
#     "Branch":"CSC",
#     "Place":"Hyderabad",
#     "role":"engineering"
# }
# Biodata .pop("role")
# print(Biodata)
# #popitem
# Biodata.popitem()
# print(Biodata)
# Biodata.popitem()
# print(Biodata)
# Biodata.popitem()
# print(Biodata)
# Biodata.popitem()
# print(Biodata)
# #del(delete)
# Biodata={
#     "name":"archana",
#     "RollNO":34,
#     "blood group":"O+",
#     "Branch":"CSC",
#     "Place":"Hyderabad",
#     "role":"engineering"
# }
# del Biodata["blood group"]
# print(Biodata)
# #clear
# Biodata.clear()
# print(Biodata)

# Biodata={
#     "name":"archana",
#     "RollNO":34,
#     "blood group":"O+",
#     "Branch":"CSC",
#     "Place":"Hyderabad",
#     "role":"engineering"
# }
# Biodata.keys()
# print(Biodata.keys())
# Biodata.values()
# print(Biodata.values())
# Biodata.items()
# print(Biodata)
# #updating update
# Biodata.update({"Place":"kamareddy","role":"software developeer"})
# print(Biodata)
# data={
#     "name":"archana",
#     "RollNO":34,
#     "blood group":"O+",
#     "Branch":"CSC",
#     "Place":"Hyderabad",
#     "role":"software engineering"
# }
# for i in data:
#     print(i)
# for i in data.keys():
#     print(i)
# for i in data.values():
#     print(i)
# for i in data.items():
#     print(i)  
