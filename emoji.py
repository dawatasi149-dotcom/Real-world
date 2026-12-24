import demoji
demoji.download_codes()
text = str(input("Enter a emoji : "))

a1 = demoji.findall(text)
print(a1)