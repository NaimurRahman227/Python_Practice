import json

data = {
    'name' : 'naimur',
    'age' : 12 ,
    'logged' : True
}

json_string = json.dumps(data , indent =4)

print(json_string)

#deserialization 
datta = '{"name" : "naimur" , "age" : 34 , "log" : true}'

python_dict = json.loads(datta)
print(python_dict)