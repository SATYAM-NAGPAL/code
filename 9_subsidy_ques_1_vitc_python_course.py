a ="yes"
while(a=="yes"):
    b=int(input("Press 1/2/3 to compute the Subsidy of Rice/Wheat/Maize"))
    c=int(input("ENTER THE MARKET RATE OF CROP"))
    d=int(input("ENTER THE YIELD OF CROP"))
    if (b==1):
        subsidy = d*c+100
        print("crop=rice  subsidy=", subsidy ,"yield = " , d, "market rate = " , c )
    elif(b==2):
        subsidy = d*c+200
        print("crop=wheat  subsidy=", subsidy ,"yield = " , d, "market rate = " , c )
    elif(b==3):
        subsidy = d*c+300
        print("crop=maize subsidy=", subsidy ,"yield = " , d, "market rate = " , c )
    a=input("DO YOU WANT TO CONTINUE ?? yes/no")
print("THANK YOU")

