import sys
def attandance_status(held,attandence):
    try:
        held=int(sys.argv[1])
        attended=int(sys.argv[2])
    except IndexError:
        heid=int(input("Ënter total classes held:"))
        attanded=int(input("Ënter classes attende:"))
    except ValueError:
        print("please enter valid integers:")
        sys.exit(1)
        print(attandance_status(held,attended))
        if__name__=="__main__"
