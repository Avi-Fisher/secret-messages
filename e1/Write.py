class Write():

    @staticmethod
    def creat_message():

        message = input("enter your message")
        return message


    @staticmethod
    def encrypt(message):
        encrypt_message = ""

        for c in message:
            if 'a' <= c <= 'z':
               encrypt_message += chr(122 - ord(c) + 97)

            elif 'A' <= c <= 'Z':
                encrypt_message += chr(90 - ord(c) + 65)

            else:
                encrypt_message += c

        return encrypt_message


    @staticmethod
    def creat_file(message):
        name_file = input("enter your file name")

        with open(f"{name_file}.txt","w") as f:
            f.write(message)

        return f"{name_file}.txt"


    @staticmethod
    def dcrypt_file(file):

        with open(file,"r") as f:
            message = f.read()

        return Write.encrypt(message)


































