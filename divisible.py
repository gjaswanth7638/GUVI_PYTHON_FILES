for x in range(0,16):
  if x%3==0 and x%5==0:
    print("fizzbuzz",x)
  elif x%3==0:
    print("fizz",x)
  elif x%5==0:
    print("buzz",x)
  else:
    print(x)
