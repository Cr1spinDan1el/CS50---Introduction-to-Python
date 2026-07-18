def fuel():
    while True:
        try:
            frac=input('Enter fraction:')
            x,y=frac.split('/')
            x=int(x)
            y=int(y)
            if x>y:
                continue
            elif x<0 or y<0:
                continue
        except ZeroDivisionError:
            print('Cant divide number with zero')
        except ValueError:
            print('Value error,input again')
        except NameError:
            pass

        else:
            percent=(round((x/y)*100))
            if percent<=1:
                print('E')
            elif percent>=99:
                print('F')
            else:
                print(f'{percent}%')
            break
fuel()
