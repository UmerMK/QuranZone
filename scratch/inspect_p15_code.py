with open('lib/screens/qaida_nooraniyah_screen.dart', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('pageNumber: 15')
start = text.rfind('QaidaPage(', 0, idx)
end = text.find('pageNumber: 16', idx)
end = text.rfind('QaidaPage(', 0, end)

print(text[start:end])

