bio=int(input("enter your bio mark :"))
physic=int(input("enter your physic mark :"))
chemistry=int(input("enter your chemistry mark :"))
math=int(input("enter your math mark :"))
english=int(input("enter your english mark :"))
urdu=int(input("enter your urdu mark :"))
islamiat=int(input("enter your islamiat mark :"))

final_mark=bio+physic+chemistry+math+english+urdu+islamiat
print("final mark = ",final_mark)

percentage=final_mark/700*100

if percentage>=80:
    print("grade A+")

elif percentage>=70:
    print("grade A")

elif percentage>=60:
    print("grade B")    
