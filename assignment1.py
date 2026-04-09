def foo(a:list[int])->None:
    a.append(3)
def main():
    b=[1,2]
    foo(b)
    print(b)

main()