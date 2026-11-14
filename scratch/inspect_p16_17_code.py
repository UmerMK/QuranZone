with open('lib/screens/qaida_nooraniyah_screen.dart', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('pageNumber: 16')
start = text.rfind('QaidaPage(', 0, idx)
end = text.find('pageNumber: 17', idx)
end = text.find('// ── Section 2: Lesson 12', end)

print(text[start:end])

