import time

def main():
    time.sleep(1)


if __name__ == '__main__':
    #Time Messurement
    start = time.strftime("%D %T", time.localtime(time.time()))
    print("Start time: ", start)
    print("Starting MES-Lite")
    main()
    end = time.strftime("%D %T", time.localtime(time.time()))
    print("End Time:    " + end)