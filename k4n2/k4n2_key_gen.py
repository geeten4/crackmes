import sys


def rol4(value: int, count: int) -> int:
    """ rolling 32bit number """
    value &= 0xffffffff  # ensure 32-bit
    count %= 32
    return ((value << count) | (value >> (32 - count))) & 0xffffffff


def key_gen(username: str) -> str:
    """ generates key given a username """
    v31 = len(username)

    # ------------ making v24
    v11, v9, v10 = 0, 0, 0
    while v9 != v31:
        v11 = v9 + ord(username[v9])
        v10 += v11
        v9 += 1
    v24 = rol4(v11, 1) ^ 0x1E240

    # ------------ making v13
    v13, v12 = 0, 0
    while v12 != v31:
        v13 += (6 * ord(username[v12])) ^ ord(username[v12])
        v12 += 1

    # ------------ making v26
    v26 = v31 + 5

    # ------------ making v25
    var_4D8 = 0x19f2ac  # NOTE: ?? constant memory address of an empty data block
    edi = var_4D8 + 0x19 * 4
    v25 = edi + 4

    # ------------ making v30
    v3 = 0
    v4 = ord(username[0])
    if ( v4 >= 97 ):
        v4 -= 32
    v5 = v4 * v4
    v6 = v31 - 1
    while v6:
        v7 = ord(username[v3])
        v8 = ord(username[v3 + 1])

        if ( v7 >= 97 ):
            v7 -= 32
                
        if ( v8 >= 97 ):
            v8 -= 32
        
        v3 += 1
        v5 = (v7 * (v8 + v5)) & 0xffffffff  # meant to overflow for uint32
        v6 -= 1

    v30 = v5 

    # ------------ making v27
    v27 = v31
    v27 += edi

    # ------------ making v29
    v29 = 2 * v31

    # ------------ making v28
    v28 = 3 * edi
    
    return f"{v24:X}{v24 + v13}-{v26}{v25:X}-{v30}{v27}-{v29:X}{v28:X}"


if __name__ == '__main__':
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <username>")
        sys.exit(1)

    print(key_gen(sys.argv[1]))
