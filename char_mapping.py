import string


char_key = {
 'A': 'aaa',
 'B': 'aab',
 'C': 'aac',
 'D': 'aad',
 'E': 'aba',
 'F': 'abb',
 'G': 'abc',
 'H': 'abd',
 'I': 'aca',
 'J': 'acb',
 'K': 'acc',
 'L': 'acd',
 'M': 'ada',
 'N': 'adb',
 'O': 'adc',
 'P': 'add',
 'Q': 'baa',
 'R': 'bab',
 'S': 'bac',
 'T': 'bad',
 'U': 'bba',
 'V': 'bbb',
 'W': 'bbc',
 'X': 'bbd',
 'Y': 'bca',
 'Z': 'bcb',
 'a': 'bcc',
 'b': 'bcd',
 'c': 'bda',
 'd': 'bdb',
 'e': 'bdc',
 'f': 'bdd',
 'g': 'caa',
 'h': 'cab',
 'i': 'cac',
 'j': 'cad',
 'k': 'cba',
 'l': 'cbb',
 'm': 'cbc',
 'n': 'cbd',
 'o': 'cca',
 'p': 'ccb',
 'q': 'ccc',
 'r': 'ccd',
 's': 'cda',
 't': 'cdb',
 'u': 'cdc',
 'v': 'cdd',
 'w': 'daa',
 'x': 'dab',
 'y': 'dac',
 'z': 'dad',
 '.': 'dba',
 ',': 'dbb',
 ' ': 'dbc',
 '!': 'dbd',
 '?': 'dca',
 '"': 'dcb',
 '\'': 'dcc',
 '': 'dcd',
 '': 'dda',
 '': 'ddb',
 '': 'ddc',
 '': 'ddd',
}


def code_to_character(code):
    for i in char_key:
        if char_key[i] == code:
            return i
    return None


if __name__ == "__main__":
    # print(char_mapping)
    code_to_character('cab') 
