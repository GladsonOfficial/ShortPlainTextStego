import char_mapping
import algorithm_handler
import pyperclip

OUTPUT_FILE = 'output.txt'

# Encoding related function
def get_input_from_user():
    print("\nEnter public message")
    message = input('>')
    return message

def get_secret_message_from_user():
    print("\nEnter secret message")
    message = input('>')
    return message

def embed_secret_message_in_public_message(public_message, secret_message):
    full_message = algorithm_handler.embed_secret_message_in_public_message(public_message, secret_message)
    return full_message

def extract_secret_message(full_message):
    secret_message = algorithm_handler.extract_and_decode_secret_message(full_message)
    return secret_message



# Decoding related function
def get_embedded_message_from_user():
    print("\nEnter message with secret message")
    message = input()
    return message


# UI handling
def encode():
    public_message = get_input_from_user()
    secret_message = get_secret_message_from_user()
    embedded_message = embed_secret_message_in_public_message(public_message, secret_message)
    
    pyperclip.copy(embedded_message)
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        f.write(embedded_message)
        print(f"""Message encoded successfully!\n
The encoded message is copied to clipboard and you can also find it in {OUTPUT_FILE}.""")

    input("Press Enter to continue...")



def decode():
    embedded_message = get_embedded_message_from_user()
    secret_message = extract_secret_message(embedded_message)

    print("\n\n---SECRET MESSAGE---")
    print(secret_message)
    input("Press Enter to continue...")

def show_banner():
    print(r"""
-------------------------------------------------------------------------------
  _________.__                      __     __________ .__           .__         
 /   _____/|  |__    ____ _______ _/  |_   \______   \|  |  _____   |__|  ____  
 \_____  \ |  |  \  /  _ \\_  __ \\   __\   |     ___/|  |  \__  \  |  | /    \ 
 /        \|   Y  \(  <_> )|  | \/ |  |     |    |    |  |__ / __ \_|  ||   |  \
/_______  /|___|  / \____/ |__|    |__|     |____|    |____/(____  /|__||___|  /
 _______\/__    \/          __       _________  __               \/          \/ 
 \__    ___/____  ___  ____/  |_    /   _____/_/  |_   ____    ____    ____     
   |    |  / __ \ \  \/  /\   __\   \_____  \ \   __\_/ __ \  / ___\  /  _ \    
   |    | |  ___/  >    <  |  |     /        \ |  |  \  ___/ / /_/  >(  <_> )   
   |____|  \_____>/__/\_ \ |__|    /_______  / |__|   \___  >\___  /  \____/    
                        \/                 \/             \//_____/             

                                                                    - VIRTUOSOS
-------------------------------------------------------------------------------
          """)
def main():
    show_banner()
    while True:
        user_choice = input("Please select your choice:\n(E)ncode\n(D)ecode\n")
        
        if user_choice.lower() == 'e':
            encode()
            break
        elif user_choice.lower() == 'd':
            decode()
            break
        else:
            print("Please select a valid choice")

    

if __name__ == "__main__":
    main()
    # embedded_message = embed_secret_message_in_public_message('public message', 'secret')
    # print(f'output: {embedded_message}')
    #
    # extracted_message = extract_secret_message(embedded_message)
    # print(f'secret: {extracted_message}')
