alphabet = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
    'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z'
]

def cipher_encrypt_decrypt(text, shift, encode_or_decode):
    cipher_text = ""
    if encode_or_decode == 'decode':
        shift *= -1
    for letter in text:
        if letter not in alphabet:
            cipher_text += letter
        else:
            shifted_position = alphabet.index(letter) + shift
            shifted_position %= len(alphabet)
            cipher_text += alphabet[shifted_position]
    print(f"Here is the {encode_or_decode}d result: {cipher_text}")

continue_flag: bool = True
while continue_flag:
    direction = input("Type 'encode' or 'decode' to encode/decode letters:\n")
    original_text = input("Type your message:\n").lower()
    shift_number = int(input("Type your shift number:\n"))

    cipher_encrypt_decrypt(original_text, shift_number, direction)

    restart = input("Type 'yes' or 'no':\n").lower()
    if restart == 'no':
        continue_flag = False
        print("Goodbye!")

