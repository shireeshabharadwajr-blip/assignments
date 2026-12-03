def para_funct(pet,name):
    print("I have a",pet)
    print("my ",pet+" name is",name)

def sy_func(name,/):
    print("Hello",name)

para_funct("dog","Buddy")
para_funct("Buddy","dog")
sy_func("Roopa")