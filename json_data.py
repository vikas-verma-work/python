# JSON stands for jsavscript object notation, and it is used to store and pass data.
# python have a in build module to deal with json.

import json

# to convert json string into dict
x =  '{ "name":"John", "age":30, "city":"New York"}'

my_dict = json.loads(x)
print(my_dict, type(my_dict))

# to convert python object into json
jdata = json.dumps(my_dict)
print(jdata, type(jdata))

# dumps convert it into single json string to format we have a parameter called indent
formatted_jdata = json.dumps(my_dict,indent=3)
print(formatted_jdata)

# we can also change the json saperator default is ',' and ':'
diff_spaerator = json.dumps(my_dict,indent=4,separators=('.','='))
diff_spaerator = json.dumps(my_dict,indent=2,separators=('/','@'))
print(diff_spaerator)

# we can also order the data.
print(json.dumps(my_dict,indent=5,sort_keys = True))