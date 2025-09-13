def stop(text):

    if text.lower() == "стоп":
        exit()
    if float(text):
        exit()
    else:
        print("введите число или стоп")
        stop(input(" :"))
stop(input(" :"))

