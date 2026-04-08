lst=[3,12,246,222,346]
nxt_prime=[ ]
for num in lst:
    temp=num
    sum=0
    while temp!=0:
        rem=temp%10
        sum+=rem
        temp=temp//10
    count=0
    for i in range(1,sum+1):
        if sum%i==0:
            count+=1
    if count==2:
        nxt_prime.append(num)
print(nxt_prime)
      