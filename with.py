with open ("de.txt","w") as file:
    file.write("this is a sample text ")
with open("de.text","r")as file:
    print(file.read())
    
    #with CSV
    with open("employee.CSV","w") as file:
        file.write("Id,name,dept\n")
        file.write("11,joy,it\n")
        file.write("12,john,hr\n")