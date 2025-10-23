import random

def password_generator():
    availableletters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    availablenumbers = "1234567890"
    availablesymbols = "!@#$%^&*()_+-=:[]{}/,.<>?~`"

    letterlist = list(availableletters)
    numlist = list(availablenumbers)
    symlist = list(availablesymbols)

    limitlist = [11, 12, 13, 13, 15, 16, 17, 18]
    limiter = random.choice(limitlist)

    randomsubtractor = random.choice(range(2, limiter - 1))

    numlimit = limiter - randomsubtractor

    letterlimit = random.choice(range(1, limiter - numlimit))

    symlimit = limiter - numlimit - letterlimit

    passwordlist = []
    lettercounter = 0
    numcounter = 0
    symcounter = 0

    while lettercounter < letterlimit:
        randomletter = random.choice(letterlist)
        passwordlist.append(randomletter)
        lettercounter = lettercounter + 1
    while numcounter < numlimit:
        randomnum = random.choice(numlist)
        passwordlist.append(randomnum)
        numcounter = numcounter + 1
    while symcounter < symlimit:
        randomsym = random.choice(symlist)
        passwordlist.append(randomsym)
        symcounter = symcounter + 1

    random.shuffle(passwordlist)
    password = ''.join(passwordlist)

    return password

def is_generated_password_random(gp1, gp2, gp3, gp4, gp5):
    password_list = [gp1, gp2, gp3, gp4, gp5]
    is_random = None
    for pw in password_list:
        is_random_counter = 0
        for pw_to_compare in password_list:
            if pw == pw_to_compare:
                is_random_counter = is_random_counter + 1
            if is_random_counter == 2:
                is_random = False
            else:
                pass
    if is_random != False:
        is_random = True
    return is_random

def is_password_strong(pw):
    symchecker = 0
    letterchecker = 0
    numchecker = 0
    for character in pw:
        if character in letterlist:
            letterchecker = letterchecker + 1
        elif character in symlist:
            symchecker = symchecker + 1
        elif character in numlist:
            numchecker = numchecker + 1
    if symchecker <= 0 or letterchecker <= 0 or numchecker <= 0:
        is_diversity_strong = False
    else:
        is_diversity_strong = True
    if len(pw) >= 11:
        is_length_strong = True
    else:
        is_length_strong = False
    if is_length_strong == True and is_diversity_strong == True:
        is_strong = True
    else:
        is_strong = False

    return is_strong

def is_gp_eleven_through_eighteen(generated_pw):
    pwlength = len(generated_pw)
    if pwlength < 11:
        minimumcheck = False
    elif pwlength >= 11:
        minimumcheck = True
    if pwlength > 18:
        maximumcheck = False
    elif pwlength <= 18:
        maximumcheck = True
    if minimumcheck == True and maximumcheck == True:
        finalcheck = True
    else:
        finalcheck = False
    return finalcheck







def random_extra_strength(pw, chosen_option):
    shieldcount = 0
    password = pw
    if chosen_option == 'letters':
        while shieldcount < 4:
            lettershield = random.choice(letterlist)
            password = password + lettershield
            shieldcount = shieldcount + 1
    elif chosen_option == 'numbers':
        while shieldcount < 4:
            numshield = random.choice(numlist)
            password = password + numshield
            shieldcount = shieldcount + 1

    elif chosen_option == 'symbols':
        while shieldcount < 4:
            symshield = random.choice(symlist)
            password = password + symshield
            shieldcount = shieldcount + 1
    else:
        raise NameError
    return password

def personalized_extra_strength(previous_password, tail):
    tailstr = str(tail)
    password = previous_password + tailstr
    return password

def is_correct_random_extra_strength(pw, chosen_option, intended_list):
    shieldcount = 0
    password = pw
    if chosen_option == 'letters':
        while shieldcount < 4:
            lettershield = random.choice(letterlist)
            password = password + lettershield
            shieldcount = shieldcount + 1
    elif chosen_option == 'numbers':
        while shieldcount < 4:
            numshield = random.choice(numlist)
            password = password + numshield
            shieldcount = shieldcount + 1

    elif chosen_option == 'symbols':
        while shieldcount < 4:
            symshield = random.choice(symlist)
            password = password + symshield
            shieldcount = shieldcount + 1
    else:
        raise NameError
    passwordlast4 = password[-4:]
    check = 0
    for character in passwordlast4:
        if character in intended_list:
            check = check + 1
    if check == 4:
        finalcheck = True
    elif check != 4:
        finalcheck = False

    return finalcheck


def load_taken_usernames(txtfile):
    usernamelist = []
    openfile = open(txtfile)
    usernames = openfile.readlines()
    for username in usernames:
        almostfinalusername = username.replace("\n", "")
        finalusername = almostfinalusername.lower()
        usernamelist.append(finalusername)
    return usernamelist

def is_username_duplicate(list_of_usernames, username):
    taken_usernames_dictionary = {}
    for name in list_of_usernames:
        if name not in taken_usernames_dictionary:
            taken_usernames_dictionary[name] = 1
    namechecker = str(username)
    namechecker = namechecker.strip(' ')
    namechecker = namechecker.lower()
    if namechecker not in taken_usernames_dictionary:
        taken_usernames_dictionary[namechecker] = 1
    elif namechecker in taken_usernames_dictionary:
        taken_usernames_dictionary[namechecker] = taken_usernames_dictionary[namechecker] + 1
    if taken_usernames_dictionary[namechecker] == 2:
        is_duplicate = True
    elif taken_usernames_dictionary[namechecker] == 1:
        is_duplicate = False
    return is_duplicate


def username_creator():
    spacecounter = 0
    name = ''
    name = input('Please enter desired username: ')
    no_empty_checker = 0
    if len(name) == 0 or name == ' ':
        no_empty_checker = 1

    for character in name:
        if character == ' ':
            spacecounter = spacecounter + 1
        else:
            pass
    while spacecounter > 1 or is_username_duplicate(taken_usernames, name) == True or no_empty_checker == 1:
        if spacecounter > 1:
            print(f'Error: Only one space is allowed in your username.')
        elif no_empty_checker == 1:
            print(f'Error: Username must contain characters.')
        elif is_username_duplicate(taken_usernames, name) == True:
            print(f'Error: The entered username is already taken.')
        name = input('Please enter desired username: ')
        spacecounter = 0
        no_empty_checker = 0
        if len(name) == 0 or name == ' ':
            no_empty_checker = 1
        for character in name:
            if character == ' ':
                spacecounter = spacecounter + 1
            else:
                pass
    print(f"Username successfully created. Greetings {name}.")
    namecheck = name.strip(' ')
    namecheck = namecheck.lower()
    taken_usernames.append(namecheck)
    taken_usernames_dictionary[namecheck] = 1
    return name





def log_in(password_object, username_object):
    username_attempt = input('Username: ')
    password_attempt = input('Password: ')
    lock_out_counter = 5
    while (password_attempt != password_object or username_attempt != username_object):
        if (lock_out_counter - 1) > 1:
            lock_out_counter = lock_out_counter - 1
            log_in_status = f'Invalid login credentials. {lock_out_counter} attempts remaining.'
            print(log_in_status)
            username_attempt = input('Username: ')
            password_attempt = input('Password: ')

        elif (lock_out_counter - 1) == 1:
            lock_out_counter = lock_out_counter - 1
            log_in_status = f'Invalid login credentials. {lock_out_counter} attempt remaining.'
            print(log_in_status)
            username_attempt = input('Username: ')
            password_attempt = input('Password: ')

        elif (lock_out_counter - 1) < 1:
            log_in_status = f'Reached maximum number of login attempts. You have been temporarily restricted from making further attempts.'
            print(log_in_status)
            exit()
    if password_attempt == password_object:
        password_check = True
    elif password_attempt != password_object:
        password_check = False
    if username_attempt == username_object:
        username_check = True
    elif username_attempt != username_object:
        username_check = False
    if password_check == True and username_check == True:
        log_in_status = f'Successfully logged in. Welcome {username_object}.'
    return log_in_status




availableletters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
availablenumbers = "1234567890"
availablesymbols = "!@#$%^&*()_+-=:[]{}/,.<>?~`"
letterlist = list(availableletters)
numlist = list(availablenumbers)
symlist = list(availablesymbols)
taken_usernames = load_taken_usernames('usernamesfile.txt')
taken_usernames_dictionary = {}
for name in taken_usernames:
    if name not in taken_usernames_dictionary:
        taken_usernames_dictionary[name] = 1
print(f'List of taken usernames: {taken_usernames}')
print(f'\n')




password = password_generator()
print(f'Generated Password: {password}')
print(f'\n')

password = random_extra_strength(password, 'letters')
password = personalized_extra_strength(password, 'more')
print(f'Extra strength successfully added.\nFinal Password: {password}')
print(f'\n')


username = username_creator()
print(f'\n')

print(f'Your Username: {username}')
print(f'Your Password: {password}')
print(f'\n')

print(f'Commencing login...Please enter your username and password to access your account.')
print(log_in(password, username))



