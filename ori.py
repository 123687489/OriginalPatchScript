import sys

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("argment error")
        sys.exit(1)
    try:
        with open(sys.argv[1], "rb") as f:
            data = bytearray(f.read())
    except Exception as e:
        print(e)
        sys.exit(1)
    try:
        with open(sys.argv[2], "r") as f:
            restore = len(sys.argv) >= 4 and sys.argv[3] == "restore"
            num1 = 1
            num2 = 2
            if restore:
                temp = num1
                num1 = num2
                num2 = temp
            for line in f:
                parts = line.split()
                if len(parts) != 3:
                    continue
                offset = int(parts[0][:-1], 16)
                before = int(parts[num1], 16)
                after = int(parts[num2], 16)
                assert data[offset] == before, "different choice"
                data[offset] = after
    except Exception as e:
        print(e)
        sys.exit(1)

    try:
        with open(sys.argv[1], "wb") as f:
            f.write(data)
        if restore:
            print("Restore completed  successfully!!")
        else:
            print("Patch completed successfully!!")
    except Exception as e:
        print(e)
        sys.exit(1)
