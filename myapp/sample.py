import json

def validate_age(age):
    if age<0:
        raise ValueError('Age must be greater than 0')

def add(a,b):
    return a+b

def save_dict(_dict,filepath):
  json.dump(_dict,open(filepath, 'w'))
  print('Saved')

