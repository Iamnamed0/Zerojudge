n=int(input())
ans=[]
for i in range(n):
  x=list(map(int,input().split()))
  if x[1]-x[0]==x[2]-x[1] and x[2]-x[1]==x[3]-x[2]:
    x.append(x[3]+x[3]-x[2])
  elif x[1]/x[0]==x[2]/x[1] and x[2]/x[1]==x[3]/x[2]:
    x.append(int(x[3]*x[3]/x[2]))
  ans.append(x)
for _ in ans:
  print(*_)