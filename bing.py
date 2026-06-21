is_male = False
is_female = True
is_Tall= True
if is_male and is_female:
    print("You are a Male or Female ")
elif is_male and  not is_female:
    print("You are a Male and are tall")
elif not is_male and is_female:
    print("You are a female and are tall ")
else:
    print("You are not a Male or Female and are tall")