while True:
  a=input("Enter student name:")
  b=input("Enter Age:")
  c=input("Enter college name:")
  print("-----------ID CARD------------------")
  print("NAME:",a)
  print("AGE:",b)
  print("COLLEGE:",c)
  print("-------------------------------------")
  choice=input("generate another id card:")
  if choice == "no":
    break
print("Thank you!")
