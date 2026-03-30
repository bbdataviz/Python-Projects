def add_setting(dictionary, keyvalue):
    key_input = keyvalue[0].lower()
    value_input = keyvalue[1].lower()
    for key in dictionary.items():
        if key == key_input:
            return f"Setting '{key}' already exists! Cannot add a new setting with this name."
        else:
            dictionary.update({key_input: value_input})
            return f"Setting '{key_input}' added with value '{value_input}' successfully!"
            

def update_setting(dictionary, keyvalue):
    key_input = keyvalue[0].lower()
    value_input = keyvalue[1].lower()
    if key_input in dictionary:
        dictionary.update({key_input:value_input})
        return f"Setting '{key_input}' updated to '{value_input}' successfully!"
    else:
        return f"Setting '{key_input}' does not exist! Cannot update a non-existing setting."


def delete_setting(dictionary, key):
    key_input = key.lower()
    for key in dictionary.keys():
        if key == key_input:
            dictionary.pop(key)
            return f"Setting '{key}' deleted successfully!"
    else:
        return "Setting not found!"


def view_settings(dictionary):
    if not dictionary:
        return "No settings available."
    else:
        formatted_settings = 'Current User Settings:\n' + ''.join(f"{key.capitalize()}: {value}\n" for key, value in dictionary.items())
    return formatted_settings


test_settings = {
    'theme': 'light'
}

print(add_setting(test_settings, ('THEME', 'dark')))
print(add_setting(test_settings, ('volume', 'high')))
print(update_setting(test_settings, ('theme', 'dark')))
print(delete_setting(test_settings, 'theme'))
print(view_settings(test_settings))