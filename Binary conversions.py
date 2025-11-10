#Converts a decimal number to a binary number
def decimal_to_binary(decimal, bit_width):
    binary = bin(decimal)[2:]
    if len(binary) < bit_width:
        binary = binary.zfill(bit_width)
    else:
        binary = binary[-bit_width:]
    return binary

#Inputs from the user
def decimal_input():
    return int(input("Enter positive decimal number: "))
def bit_width_input():
   return int(input("Enter bit width"))

#Applying the twos complement method
def apply_twos_complement(binary, bit_width):
    inverted = ''.join(['1' if bit == '0' else '0' for bit in binary])
    return decimal_to_binary(int(inverted, base=2) + 1, bit_width)

#Uses the other functions and prints the result
def main():
   decimal=decimal_input()
   bit_width=bit_width_input()
   binary=decimal_to_binary(decimal,bit_width)
   print("decimal number:{}".format(decimal))
   print("Negative binary representation:{}".format(apply_twos_complement(binary,bit_width)))

if __name__=="__main__":
    main()