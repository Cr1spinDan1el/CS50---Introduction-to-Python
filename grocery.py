def main():
   grocery={}
   while True:
    try:
        item=input().upper()
    except EOFError:
        print()
        break
    else:
        if item in grocery:
            grocery[item]+=1
        else:
            grocery[item]=1
    for x in sorted(grocery):
    print(grocery[x],x)


main()

