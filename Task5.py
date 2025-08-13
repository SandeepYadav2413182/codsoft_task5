contact={}
op="null"
while (op.lower()).strip()!="exit":
    print("CONTACT  LIST")
    print("Add Contact\tView Contact\tSearch Contact\tUpdate Contact\tDelete Contact\tExit")
    op=input("Enter the operation you wish to perform: ")
    
    #ADD SECTION 
    if (op.lower()).strip()=="add contact" or (op.lower()).strip()=="add":
        number=input("\nEnter the phone number: ")
        if number.isnumeric():
            name=input("Enter the Contact Name: ")
            email=input("Enter the email(vaild): ")
            address=input("Enter the address: ")
            contact[number]=[name,email,address]
            print("\nCONTACT ADDED SUCCESSFULLY \n")
        else:
            print("\nEnter a Valid number\n")
        
    #VIEW SECTION
    elif (op.lower()).strip()=="view contact" or (op.lower()).strip()=="view":
        Len=len(list(contact.keys()))
        if Len==0:
            print("\nThe List is Empty.\n")
        else:
            numList=list(contact.keys())
            values=list(contact.values())
            for i in range(0,Len):
                l=values[i]
                print("Contact Name: ",l[0]," Contact Number: ",numList[i])
                print("\n")
    
    #SEARCH SECTION
    elif (op.lower()).strip()=="search contact" or (op.lower()).strip()=="search":
        values=list(contact.values())
        mode=input("\nMODE OF SEARCH (by name=1/by number=2): ")
        if (mode.strip())=="1":
            print("\t---SEARCH MODE VIA NAME---")
            namesearch=input("\nEnter the name for search: ")
            tracker=0
            for i in range(0,len(list(contact.values()))):
                l=values[i]
                if l[0]==namesearch:
                    print("\nCONTACT FOUND\nContact Name: ",namesearch,"\tContact Number: ",list(contact.keys())[i])
                    tracker=tracker+1
            if tracker==0:
                print("\nContact Not Found in List\n")
        elif (mode.strip())=="2":
            print("\t--SEARCH MODE VIA NUMBER--")
            tracker=0
            numsearch=input("\nEnter the number for search: ")
            for i in range(0,len(list(contact.keys()))):
                if list(contact.keys())[i]==numsearch:
                    l=values[i]
                    print("\nCONTACT FOUND\nContact Name: ",l[0],"\tContact Number: ",numsearch)
                    tracker=tracker+1
            if tracker==0:
                print("\nContact Not Found in List\n")
        
    #UPDATE SECTION
    elif (op.lower()).strip()=="update contact" or (op.lower()).strip()=="update":
        field=input("\nEnter the field you wish to update(Name/Number/Email/Address): ")
        numList=list(contact.keys())
        values=list(contact.values())
        if (field.lower()).strip()=="name":
            ref=input("Enter the number of the contact you wish to change the name of: ")
            if ref in numList:
                newname=input("Enter the new name: ")
                for i in range(0,len(numList)):
                    if numList[i]==ref.strip():
                        l=values[i]
                        l[0]=newname
                        contact[numList[i]]=l 
                        print("\nUPDATED\n")
            else:
                print("\nNUMBER NOT IN LIST\n")
        elif (field.lower()).strip()=="number":
            ref=input("Enter the name of the contact you wish to change the number of: ")
            tracker=0
            for i in range(0,len(numList)):
                l=values[i]
                if l[0]==ref:
                    tracker=tracker+1
                    newnumber=input("Enter the new number: ")
                    if newnumber.isnumeric():
                        contact[newnumber]=contact.pop(list(contact.keys())[i])
                        print("\nUPDATED\n")
                    else:
                        print("\nNOT A VALID NEW NUMBER\n")
            if tracker==0:
                print("\nNAME WAS NOT FOUND IN THE LIST\n")
        elif (field.lower()).strip()=="email":
            ref=input("Enter the number of the contact you wish to change the email of: ")
            if ref in numList:
                newemail=input("Enter the new vaild email: ")
                for i in range(0,len(numList)):
                    if numList[i]==ref.strip():
                        l=values[i]
                        l[1]=newemail
                        contact[numList[i]]=l
                        print("\nUPDATED\n")
            else: 
                print("\nNUMBER NOT IN LIST\n")
        elif (field.lower()).strip()=="address":
            ref=input("Enter the number of the contact you wish to change the address of: ")
            if ref in numList:
                newaddress=input("Enter the new address: ")
                for i in range(0,len(numList)):
                    if numList[i]==ref.strip():
                        l=values[i]
                        l[2]=newaddress
                        contact[numList[i]]=l
                        print("\nUPDATED\n")
            else:
                print("\nNUMBER NOT IN LIST\n")
        else:
            print("\nNOT A VALID FIELD \n")
    
    #DELETE SECTION
    elif (op.lower()).strip()=="delete contact" or (op.lower()).strip()=="delete":
        conform="no"
        while (conform.lower()).strip() !="yes":
            number=input("Enter the number you wish to delete: ")
            conform=input("DO YOU WISH TO DELETE(YES/NO): ")
        if (conform.lower()).strip()=="yes":
            del contact[number]
            print("\nCONTACT DELETED FORM THE LIST\n")
        
    #MISC SECTION
    elif (op.lower()).strip()!="exit":
        print("\n---NOT A VALID OPERATION---\n")
    
    else:
        print("\n")
        print("\n---Thank You for Using Our Services---")

    
