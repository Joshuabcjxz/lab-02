print ("\n Task 2.1: Matching simple text 'at' ")
pattern = r"at"
text = "The cat sat on the mat."

matches = re.findall(pattern, text)
print(matches)
