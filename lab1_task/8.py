lower = "abcdefghijklmnopqrstuvwxyz"
upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
shift = 3
shift_dic = {}
for i, ch in enumerate(lower):
    shift_dic[ch] = lower[(i + shift) % 26]
for i, ch in enumerate(upper):
    shift_dic[ch] = upper[(i + shift) % 26]

def shift(text):
    result = []
    for ch in text:
        if ch in shift_dic:
            result.append(shift_dic[ch])
        else:
            result.append(ch)
    return "".join(result)
print(shift("Hello, world!"))