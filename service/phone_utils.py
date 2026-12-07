# International Format => +923071234567
# total_length with "+" => 13 

def normalize_phone(phone_number):
    temp_phone_number = phone_number # for checking Characters in number (we create a copy of real number)
    temp_phone_number = temp_phone_number.strip()
    temp_phone_number = temp_phone_number.replace(" ", "").replace("-", "").replace("(","").replace(")","")
    
    if temp_phone_number.startswith("+"):
        temp_phone_number = temp_phone_number[1:]
    if not temp_phone_number.isdigit():
        raise ValueError("Phone number must contain only digits and leading '+'")
    
    normalized_number = normalize(temp_phone_number)
        
    if not normalized_number.startswith("+923") or len(normalized_number) !=13:
        raise ValueError("Invalid Pakistani Phone-Number Format")
    
    return normalized_number
    

def normalize(phone):
    # already in international format (Pakistani number)
    if phone.startswith("+92"):
        return phone
        # case: 03071234567
    elif phone.startswith("03"):
        phone = "+92" + phone[1:]
        return phone
    # case: 923071234567
    elif phone.startswith("92"):
        phone = "+" + phone
        return phone
    # case: 00923071234567
    elif phone.startswith("0092"):
        phone = "+92" + phone[4:]    
        return phone
    else: 
        raise ValueError("Unsupported Phone-Number Format")
    
    
    

# Testing normalize_phone()

# test_numbers = [
#     "03071234567",
#     "0307-1234567",
#     "923071234567",
#     "00923071234567",
#     "+923071234567"
# ]

# for number in test_numbers:
#     try:
#         result = normalize_phone(number)
#         print(number, "=>", result)
#     except ValueError as error:
#         print(number, "=> ERROR:", error)
