def substitution_encrypt(plaintext,shift):
    plaintext=plaintext.upper()
    result=""
    for char in plaintext:
        if char.isalpha():
            c=(((ord(char) - 65 +shift)%26)+65)
            result+=chr(c)
        else:
            result+=char
    return result
def substitution_decrypt(ciphertext,shift):
    return substitution_encrypt(ciphertext,-shift)
def transposition_encrypt(text,key):
    block_size=len(key)
    while len(text)% block_size !=0:
        text+='X'
    ciphertext=''
    for i in range(0,len(text),block_size):
        block=text[i:i+block_size]
        permuted=''.join(block[int(k) - 1] for k in key)
        ciphertext +=permuted
    return ciphertext
def transposition_decrypt,(ciphertext,key):
    block_size=len(key)
    plaintext=''
    for i in range(0,len(ciphertext),block_size):
        block=ciphertext[i:i+block_size]
        permuted =[''] * block_size
        for j , k in enumerate(key):
            permuted[int(k)-1] = block[j]
        plaintext += ''.join(permuted)

    return plaintext.rstrip("X")
def product_encrypt(plaintext,shift,key):
    after_sub=substitution_encrypt(plaintext,shift)
    after_trans=transposition_encrypt(after_sub,key)
    return after_trans

def product_decrypt(plaintext,shift,key):
    after_trans=transposition_decrypt(ciphertext,key)
    after_sub=substitution_decrypt(after_trans,shift)
    return after_sub


plaintext=input("Enter plaintext:")
key=input("Enter key:")
shift=int(input("Enter caesar shift value:"))
ciphertext=product_encrypt(plaintext,shift,key)
print("Encrypted: ",ciphertext)

ciphertext=input("Enter Ciphertext:")
plaintext=product_decrypt(ciphertext,shift,key)
print("Decrypted:", plaintext)
