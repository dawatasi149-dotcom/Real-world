import demoji
demoji.download_codes()
text = str(input("Enter a emoji : "))
#print emoji and text in different way
a1 = demoji.findall(text)
#print replace emoji with replace value 
print(a1)
a2=demoji.replace(text,"*")
print(a2)
#print emoji with drective text 
a3=demoji.replace_with_desc(text)
print(a3)


