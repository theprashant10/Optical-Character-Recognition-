class Person:
  lastname = "Jackson"

  def __init__(self, name):
    self.name = name


p1 = Person("Emil")
p2 = Person("Tobias")
Person.lastname = "Hansen"
print(p1.name)
print(p1.lastname)
