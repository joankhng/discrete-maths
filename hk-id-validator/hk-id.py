# check digit of Hong Kong ID card number
# Credits: miteen.hk https://www.youtube.com/watch?v=fg-qVdR2vvc
# concepts: modulus % ord filehandle

# Check validity
def check_validity(id_string):
    # Ensure the string is long enough to avoid index errors
    if len(id_string) < 10:
        return False

    check_sum = 0

    # string containing ID card number "A123456(3)"
    prefix_letter = id_string[0] # "A"
    prefix_value = ord(prefix_letter) - 64  # uses built-in ASCII conversion function - 64
    check_sum += prefix_value * 8

    # core digits = id_string[1:7]  # "123456("
    # Each char multiplied by weight based on position in string
    for i in range(1, len(id_string)):
        if i <= 6:
            current_digit = int(id_string[i])
            weight = 8 - i  # dynamically calcs 7, 6,..., 2
            check_sum += current_digit * weight

    # Evaluate check character value, "3" in "A123456(3)"
    check_char = id_string[8]
    if check_char == "A":
        check_value = 10
    else:
        check_value = int(check_char)

    # Add final check value to the total sum (weight is 1)
    check_sum += check_value * 1

    # Check validity (Modulo 11 checksum must \equiv 0)
    if check_sum % 11 != 0:
        return False # Invalid
    else:
        return True # Valid


total_invalid = 0
filename = "data2.txt"
# Read a file containing HK ID card nos
try:
    filehandle = open(filename, "r")
    print("Invalid IDs")

    for line in filehandle:
        s = line.strip()

        if not check_validity(s):
            print(s)
            total_invalid += 1

    # Close file
    filehandle.close()

    print(f"Total number of invalid IDs: {total_invalid}")

except FileNotFoundError:
     print(f"Error: The file {filename} was not found.")

stop = input("Press ENTER to quit")