name=(input("enter you name"))
username=input("enter your username")
password=int(input("enter your password"))

uname=input("enter your username to login:")
pswrd=int(input("enter your password to login:"))

if uname==username and password==pswrd:
    print("login successful")
    print("welcome to bank")
    balance=0 #initial balance
    history=[] #transaction history
else:
    print("login failed")
    print("please enter correct username or password")
    import random
    otp = random.randint(1000,9999)
    print ("your otp is:",otp)
    
    user_otp = int(input("enter your otp:"))
    if user_otp==otp:
        print("otp verified")
        print("welcome to bank")
        balance=0 #initial balance
        
        
while True:
    print("""bank
        1.deposit
        2.withdraw
        3.balance enquiry
        4.password change
        5.pin change
        6.transaction history
        7.exit
        """)
    choice=input("enter your choice:")
        
    if choice=="1":
        amount=float(input("enter your amount:"))
        balance+=amount
        history.append((amount))
        print("deposit succesful:")
        print("account balance:",balance)
    elif choice=="2":
        amount=float(input("enter your withdrawl amount:"))
        if balance>=amount:
            balance-=amount
            history.append((-amount))
            print("withdrawl succesful:")
            print ("account balance:",balance)
        else:
            print("insufficient balance:")
            
    elif choice=="3":
        print("your current account balance is:",balance)
        
    elif choice=="4":
        old_password=int(input("enter your old password:"))
        if old_password==password:
            new_password=int(input("enter your new password:"))
            confirm_password=int(input("confirm your new passwrod:"))
            if new_password==confirm_password:
                password=new_password
            print("password changed succesfully")
        else:
            print("incorrect old password")
            print("change your password using otp verification")
            import random
            otp2=random.randint(1000,9999)
            print ("your otp is:",otp2)
            user_otp2=int(input("enter your otp:"))
            if user_otp2==otp2:
                print("otp verified")
                print("change your password")
                new_password=int(input("enter your new password:"))
                confirm_password=int(input("confirm your new password:"))
                if new_password==confirm_password:
                    password=new_password
                    print("password changed successfully")
            else:
                print("incorrect otp")
                print("please enter coorect otp")
    elif choice=="5":
        new_pin=int(input("enter your new pin"))
        confirm_pin=int(input("confirm your new pin"))
        if confirm_pin==new_pin:
            print("pin changed successfully")
        else:
            print("pin mismatch")
    elif choice=="6":
        print("transaction history:")
        print(history)
    elif choice=="7":
        print("thank you for choosing us")
        
        
        
        
            
                   
                    
                    
                        
                
                
    
            
            
            
            
        
        
      
    
    
    

