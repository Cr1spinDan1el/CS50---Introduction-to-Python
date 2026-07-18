def main():
    time=input('What time is it:')
    x=convert(time)
    if 7<=x<=8:
        print('breakfast time')
    elif 12<=x<=13:
        print('lunch time')
    elif 18<=x<=19:
        print('dinner time')
    else:
        pass


def convert(time):
    hour,minute=time.split(':')
    hour=int(hour)
    minute=int(minute)
    tot= hour+(minute/60)
    return(tot)

if __name__ == "__main__":
    main()


