a,b,c=map(int,input().split())
xval=b**2-4*a*c
if xval>0:
  x1=int(((b**2-4*a*c)**0.5-b)/(2*a))
  x2=int((-(b**2-4*a*c)**0.5-b)/(2*a))
  print("Two different roots x1={} , x2={}".format(x1,x2))
elif xval==0:
  x=int(((b**2-4*a*c)**0.5-b)/(2*a))
  print("Two same roots x={}".format(x))
else:
  print("No real root")