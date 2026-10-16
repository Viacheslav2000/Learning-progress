#Haupt funktionen PYTHON
#print("Hello World")
#input("Press Enter to continue...")
#name='John' 
#print(dir(name))#Methoden und Attribute der Variable name
#print(name.upper())#Methode upper() gibt den String in Großbuchstaben zurück



#print(dir())
#print(dir(__builtins__))#Methoden und Attribute der Variable __builtins__   
#'abs', 'aiter', 'all', 'anext', 'any', 'ascii', 'bin', 'bool', 'breakpoint', 'bytearray', 'bytes', 'callable', 'chr', 'classmethod', 'compile', 'complex', 'copyright', 'credits', 'delattr', 'dict', 'dir', 'divmod', 'enumerate', 'eval', 'exec', 'exit', 'filter', 'float', 'format', 'frozenset', 'getattr', 'globals', 'hasattr', 'hash', 'help', 'hex', 'id', 'input', 'int', 'isinstance', 'issubclass', 'iter', 'len', 'license', 'list', 'locals', 'map', 'max', 'memoryview', 'min', 'next', 'object', 'oct', 'open', 'ord', 'pow',('print'),('property'),('quit'),('range'),('repr'),('reversed'),('round'),('set'),('setattr'),('slice'),('sorted'),('staticmethod'),('str'),('sum'),('super'),('tuple'),('type'),('vars'),('zip')



# name = input('Enter your name: ')
# city = input('Enter your city: ')
# age = input('Enter your age: ')
# age = int(age)  # Convert the input to an integer
# if age < 18:
#     print('You are a minor.')
# elif age >= 18 and age < 65:

#     print('You are an adult.')
# else:
#     print('You are a senior citizen.')
# print('Hello, ' + name + ' from ' + city + '!')




name = input('Enter your name: ')
#age = input('Enter your age: ')
#print(name.capitalize())  # Capitalizes the first letter of the name

#print(dir(name))  # Displays the methods and attributes of the string object 'name'
#'capitalize', 'casefold', 'center', 'count', 'encode', 'endswith', 'expandtabs', 'find', 'format', 'format_map', 'index', 'isalnum', 'isalpha', 'isascii', 'isdecimal', 'isdigit', 'isidentifier', 'islower', 'isnumeric', 'isprintable', 'isspace', 'istitle', 'isupper', 'join', 'ljust', 'lower', 'lstrip', 'maketrans', 'partition', 'removeprefix', 'removesuffix', 'replace', 'rfind', 'rindex', 'rjust', 'rpartition', 'rsplit', 'rstrip', 'split', 'splitlines', 'startswith', 'strip', 'swapcase', 'title', 'translate', 'upper', 'zfill'

#print(name.casefold())  # Converts the name to lowercase for case-insensitive comparisons
#print(name.center(40,'-'))  # Centers the name within a width of 20 characters, padded with '*'
#print(name.count('a'))  # Counts the occurrences of the letter 'a' in the name
#print(name.encode())  # Encodes the name into bytes using UTF-8 encoding   
#print(name.endswith('k'))  # Checks if the name ends with the letter 'n'
#print(name.expandtabs(10))  # Expands tab characters in the name to spaces (default is 8 spaces
#print(name.find('a'))  # Finds the index of the first occurrence of the letter 'a' in the name
# text = 'mein name ist {}, und ich bin {} Jahre alt'.format(name, age)
# print(text)  # Formats the name using the default string formatting
#print(name.index('a'))  # Finds the index of the first occurrence of the letter 'a' in the name wie count() aber gibt einen Fehler zurück, wenn der Buchstabe nicht gefunden wird
#print(name.isalnum())  # Checks if the name consists of only alphanumeric characters (letters and numbers) including no spaces or special characters
#print(name.isalpha())  # Checks if the name consists of only alphabetic characters (letters) nur Buchstaben
#print(name.isascii())  # Checks if the name consists of only ASCII characters
#print(name.isdecimal())  # Checks if the name consists of only decimal characters (digits) nur Zahlen
#print(name.isdigit())  # Checks if the name consists of only digit characters (numbers) nur Zahlen
#print(name.isidentifier())  # Checks if the name is a valid identifier (variable name) in Python ohne Leerzeichen und Sonderzeichen, darf nicht mit einer Zahl beginnen
#print(name.islower())  # Checks if the name is in lowercase letters
#print(name.isnumeric())  # Checks if the name consists of only numeric characters (numbers) nur Zahlen ohne Leerzeichen und Sonderzeichen
#print(name.isprintable())  # Checks if the name consists of only printable characters (no control characters)
#print(name.ljust(20, '*'))  # Left-justifies the name within a width of 20 characters, padded with '*'  
#print(name.join(['Hello', '!!!!']))  # Joins the list of strings with the name as the separator
#print(name.lower())  # Converts the name to lowercase letters
#print(name.lstrip())  # Removes leading whitespace characters from the name
#print(name.maketrans('a', 'k'))  # Creates a translation table to replace 'a' with 'b' in the name
#print(name.partition('a'))  # Splits the name into a tuple of three parts: the part before 'a', 'a' itself, and the part after 'a'
#print(name.removeprefix('a'))  # Removes the prefix 'a' from the name if it exists
#print(name.removesuffix('a'))  # Removes the suffix 'a' from the name if it exists 
#print(name.replace('a', 'k'))  # Replaces all occurrences of 'a' with 'b' in the name
#print(name.rfind('a'))  # Finds the index of the last occurrence of the letter 'a' in the name
#print(name.rindex('a'))  # Finds the index of the last occurrence of the letter 'a' in the name wie rfind() aber gibt einen Fehler zurück, wenn der Buchstabe nicht gefunden wird
#print(name.rjust(20, '*'))  # Right-justifies the name within a width of 20 characters, padded with '*'
#print(name.rsplit('a'))  # Splits the name into a list of substrings using 'a' as the delimiter, starting from the right
#print(name.rstrip())  # Removes trailing whitespace characters from the name
#print(name.split('a'))  # Splits the name into a list of substrings using 'a' as the delimiter
#print(name.splitlines())  # Splits the name into a list of lines based on line breaks
#print(name.startswith('a'))  # Checks if the name starts with the letter 'a'
#print(name.strip())  # Removes leading and trailing whitespace characters from the name
#print(name.swapcase())  # Swaps the case of each letter in the name (uppercase to lowercase and vice versa)
# print(name.title())  # Converts the name to title case (first letter of each word capitalized)
#print(name.translate(name.maketrans('a', 'k')))  # Translates the name using the translation table created by maketrans()
#print(name.upper())  # Converts the name to uppercase letters
#print(name.zfill(20))  # Pads the name with leading zeros to make it 20 characters long
