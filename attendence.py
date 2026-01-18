import sys

if len(sys.argv) == 2:
    class_held=int(sys.argv[1])
    class_attended=int(sys.argv[2])
else:
    class_held= 100
    class_attended=80

    percentage=(class_attended/class_held)*100
    print("attendence percentage:",percentage)
    if percentage>=75:
        print("eligible")
    else:
        print("not eligible")