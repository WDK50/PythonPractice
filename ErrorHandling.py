
try:
  f = open("demofile.txt",'w')
  try:
    f.write("Lorum Ipsum")
  except:
    print("Something went wrong when writing to the file")
  finally:
    f.close()
    print('Mission Ended')
except:
  print("Something went wrong when opening the file")


def set_age(age):
    if age < 0:
      raise ValueError("Age cannot be negative")
    print("Age set to", age)

try:
  set_age(5)
except ValueError as e:
  print("Error:", e)
