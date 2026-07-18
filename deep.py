def rev():
    x=input('The Answer to the Great Question Of Life, the Universe and Everything Is:')
    x=x.lower().strip()
    if x=='42' or x=='forty-two' or x=='forty two':
        print('Yes')
    else:
        print('No')

rev()
