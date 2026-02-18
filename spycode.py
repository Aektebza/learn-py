alphabet = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
def encrypt(message, key):
    new_message = ''
    for character in message:
        if character in alphabet:
            position = alphabet.find(character)

            new_position = (position + key) % 52

            new_character = alphabet[new_position]

            new_message += new_character
        else:
            new_message += character
    print(new_message)
def decrypt(message, key):
    new_message = ''
    for character in message:
        if character in alphabet:
            position = alphabet.find(character)

            new_position = (position - key) % 52

            new_character = alphabet[new_position]

            new_message += new_character
        else:
            new_message += character
    print(new_message)
while True:
    ch=int(input('1 = encrytion mode, 2 = decryption mode: '))
    if ch != 1 and ch != 2:
        break
    key = input('Please enter the key: ')
    key = int(key)
    message = input('Please enter a message: ')
    if ch == 1:
        encrypt(message, key) 
    elif ch == 2:
        decrypt(message, key)
