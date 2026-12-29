#1. Case conversion methods
name = "amUlYa aWaSthi"
name_2 = "aDITI aWASTHI"
print(name)
print(name.upper())
print(name.lower())
print(name.title())
print(name.capitalize())
print(name.casefold())
print(name.swapcase())
print(name_2.swapcase())
print(name_2.casefold())


#2. Searching and finding methods
name3 = "Prashant Awasthi"
print(name3.find("Awasthi"))
print(name3.rfind("t")) 
print(name3.count("a"))
print(name3.startswith("Prashant"))
print(name3.startswith("shant"))
print(name3.endswith("i"))
print(name3.endswith("Awasth"))

# 3. Removing spaces and characters
name_4 ="  Madhulika Awasthi  "
print(name_4.lstrip())
print(name_4.rstrip())
print(name_4.strip())
print("Dr.Amulya".removeprefix("Dr."))
print("report.pdf".removesuffix(".pdf"))

#4. Splitting, Joining, and Replacing
sentence = "Python is great for AI"
word = sentence.split(" ")
print(word)
print(" ".join(word))
print(sentence.replace("great", "awesome"))

#5. Checking String Content (Validation)
code = "AI2026"
digits = "12345"
letters = "Amulya"
email = "amulya@gmail.com"

print(code.isalnum())
print(digits.isdigit())
print(letters.isalpha())
print(" ".isspace())
print("ADITI".isupper())
print("aditi".islower())
def check_email(email) :
    if " " in email:
        return False
    if email.count("@") != 1:
        return False
    username, domain = email.split("@")
    if len(username)==0 or  len(domain)==0:
        return False
    if "." not in domain or domain.startswith(".") or domain.endswith("."):
        return False

    return True
print(check_email(email))

#6. Formatting and Alignment

score = 95.678
print(f"Student:{name}, Score:{score:.2f}%")
print (f"{score:.2f}")
print ("%.2f"% score)
