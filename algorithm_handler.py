import char_mapping

char_code = {
    'a': '\u200b',
    'b': '\u200c',
    'c': '\u200d',
    'd': '\ufeff'
}

# Helpers
def check_if_char_in_char_code(char):
    for i in char_code:
        if char == char_code[i]:
            return True
    return False

# encoding
def encode_to_char_sequence(message):
    encoded_message = []
    for i in message:
        encoded_letter_code = char_mapping.char_key[i]        
        encoded_letter = ''

        for j in encoded_letter_code:
            encoded_letter += char_code[j]
        
        # print(f'{i}: {encoded_letter}')
        encoded_message += [encoded_letter]

    return encoded_message

def encode(message):
    return encode_to_char_sequence(message)

# decoding
def decode(message):
    decoded_char_sequence = decode_to_char_sequence(message)

    decoded_message = char_sequence_to_message(decoded_char_sequence)
    return decoded_message

def decode_to_char_sequence(message):
    decoded_message = []
    for i in message:
        decoded_letter_code = ''
        for j in i:
            # print(i)
            if j == char_code['a']:
                decoded_letter_code += 'a'
            elif j == char_code['b']:
                decoded_letter_code += 'b'
            elif j == char_code['c']:
                decoded_letter_code += 'c'
            elif j == char_code['d']:
                decoded_letter_code += 'd'
            else:
                print("this should not have happened")
        # print(decoded_letter_code)
        decoded_message += [decoded_letter_code]

    return decoded_message

def char_sequence_to_message(char_sequence):
    message = ''
    for i in char_sequence:
        message += char_mapping.code_to_character(i)
    return message


# Embedding
def embed_secret_message_in_public_message(public_message, secret_message):
    mid_pos = len(public_message) // 2 
    encoded_secret_message_arr = encode(secret_message)
    encoded_secret_message_str = ''.join(encoded_secret_message_arr)
    
    encoded_full_message = public_message[:mid_pos] + encoded_secret_message_str + public_message[mid_pos:]
    return encoded_full_message

# Extracting
def extract_and_decode_secret_message(encoded_full_message):
    arr = extract_secret_message(encoded_full_message)
    segments = segment_encoded_message(arr)
    # print(segments)
    decoded_message = decode(segments)
    # print(decoded_message)
    return decoded_message



def extract_secret_message(encoded_full_message):
    # print("Extracting...")
    extracted_arr = []

    for i in encoded_full_message:
        if check_if_char_in_char_code(i):
            extracted_arr.append(i)

    return extracted_arr

def segment_encoded_message(encoded_arr):
    # print("Segmenting...")
    segmented_arr = []
    temp_segment = ''
    counter = 0
    max_counter = 3
    for i in encoded_arr:
        temp_segment += i
        counter += 1
        if counter >= max_counter:
            counter = 0
            segmented_arr.append(temp_segment)
            temp_segment = ''
    return segmented_arr


if __name__ == "__main__":
    full_message = embed_secret_message_in_public_message('hello', 'secret')
    print("full message")
    print(full_message)

    secret_message = extract_and_decode_secret_message(full_message)
    print("Extracting done")
    print(secret_message)

    # message = encode_to_char_sequence("hello")
    # print(f'message: {message}')
    #
    # output_message = decode(message)
    # print(output_message)

