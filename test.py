from transliterate import to_cyrillic, to_latin 
# print(to_cyrillic("Salom"))
# print(to_latin("Ассалому алейкум!"))
# print(to_cyrillic("Ozbekiston mening vatanim"))
# string.isascii()
# print("assalom".isascii())
# print("ассалом".isascii())
s = input()
if s.isascii():
    print(to_cyrillic(s))
else:
    print(to_latin(s))


