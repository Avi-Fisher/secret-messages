from xml.dom.minidom import ProcessingInstruction

from e1.Write import *


message = Write.creat_message()
encrypt1 = Write.encrypt(message)


file = Write.creat_file(encrypt1)
print(Write.dcrypt_file(file))










