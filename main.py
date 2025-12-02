# --- Binary Conversion Functions (Base 2) ---

def binary_to_decimal(binary_str):
  """returns the decimal number for the given binary digits"""
  decimal_num = 0
  n = len(binary_str)
  # Iterate from right to left (i.e., from power 2^0 upwards)
  for i in range(n):
    # The digit is at index n - 1 - i. The power is 2**i.
    if binary_str[n - 1 - i] == '1':
      decimal_num += 2**i
  return decimal_num

assert binary_to_decimal('1011') == 11
assert binary_to_decimal('00000') == 0
assert binary_to_decimal('00001') == 1
assert binary_to_decimal('11111') == 31


def decimal_to_binary(decimal_num):
  """the binary representation of the given decimal number"""

  # Special case for 0
  if decimal_num == 0:
    return '0'
  
  remainders = []

  # Repeated division by the base (2)
  while decimal_num > 0:
    remainder = decimal_num % 2
    remainders.append(str(remainder))
    
    decimal_num = decimal_num // 2
  
  # The remainders are collected in reverse order, so we reverse the list
  return "".join(remainders)[::-1]
  
assert decimal_to_binary(0) == '0'
assert decimal_to_binary(1) == '1'
assert decimal_to_binary(2) == '10'
assert decimal_to_binary(55) == '110111'
assert decimal_to_binary(389) == '110000101'


# --- Hexadecimal Conversion Functions (Base 16) ---

def hex_to_decimal(hex_str):
  """returns the decimal number for the given hexadecimal digits"""
  
  # Mapping for hexadecimal letters to their decimal values
  hex_map = {'0': 0, '1': 1, '2': 2, '3': 3, '4': 4, 
             '5': 5, '6': 6, '7': 7, '8': 8, '9': 9,
             'A': 10, 'B': 11, 'C': 12, 'D': 13, 'E': 14, 'F': 15}
  
  decimal_num = 0
  n = len(hex_str)
  
  # Ensure the input is uppercase for easier mapping
  hex_str = hex_str.upper()
  
  # Iterate from right to left, calculating powers of 16
  for i in range(n):
    hex_digit = hex_str[n - 1 - i]
    # Get the decimal value of the hex digit
    digit_value = hex_map[hex_digit] 
    
    # Add the digit value multiplied by 16 raised to the power of i
    decimal_num += digit_value * (16**i)
    
  return decimal_num

assert hex_to_decimal('F') == 15
assert hex_to_decimal('1F') == 31
assert hex_to_decimal('2A') == 42
assert hex_to_decimal('1011') == 4113 # (1*16^3 + 0*16^2 + 1*16^1 + 1*16^0)

def decimal_to_hex(decimal_num):
  """the hexadecimal representation of the given decimal number"""

  # Mapping for decimal values 0-15 to their hexadecimal characters
  hex_map = {0: '0', 1: '1', 2: '2', 3: '3', 4: '4', 
             5: '5', 6: '6', 7: '7', 8: '8', 9: '9',
             10: 'A', 11: 'B', 12: 'C', 13: 'D', 14: 'E', 15: 'F'}
  
  if decimal_num == 0:
    return '0'

  remainders = []
  base = 16 

  # Repeated division by the base (16)
  while decimal_num > 0:
    
    remainder = decimal_num % base
    # Store the hex character mapped from the remainder
    remainders.append(hex_map[remainder])
    
    decimal_num = decimal_num // base
  
  # The remainders are collected in reverse order, so we reverse the list
  return "".join(remainders)[::-1]

assert decimal_to_hex(0) == '0'
assert decimal_to_hex(15) == 'F'
assert decimal_to_hex(16) == '10'
assert decimal_to_hex(42) == '2A'
assert decimal_to_hex(389) == '185'

# Your original variable, unused in the functions:
my_string = 'abcd'