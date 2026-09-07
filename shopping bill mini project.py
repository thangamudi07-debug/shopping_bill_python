name=input()
a=int(input())
b=int(input())
c=int(input())
d=int(input())
e=int(input())
f=int(input())

print("name:",name)

print("item 1 price:",a)
print("item 1 quantity:",d)
item1_total=a*d
print("item1_total:",item1_total)

print("item 2 price:",b)
print("item 2 quantity:",e)
item2_total=b*e
print("item2_total:",item2_total)

print("item 3 price:",c)
print("item 3 quantity:",f)
item3_total=c*f
print("item3_total:",item3_total)


subtotal=item1_total+item2_total+item3_total
print("total:",subtotal)

discount=subtotal*10/100
print("discount:",discount)

tax=subtotal*5/100
print("tax:",tax)

final_amount=subtotal-discount+tax
print("final amount:",final_amount)


