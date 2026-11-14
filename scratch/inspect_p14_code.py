with open('lib/screens/qaida_nooraniyah_screen.dart', 'r', encoding='utf-8') as f:
    text = f.read()

# Find pageNumber: 14
idx = text.find('pageNumber: 14')
start = text.rfind('QaidaPage(', 0, idx)
end = text.find('pageNumber: 15', idx)
end = text.rfind('QaidaPage(', 0, end)

print(text[start:end])

