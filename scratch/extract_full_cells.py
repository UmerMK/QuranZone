import re

with open('lib/screens/qaida_nooraniyah_screen.dart', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's inspect pages around Lesson 11 (page index 14, 15, 16, 17 in code, corresponding to pages 15, 16, 17, 18 of the book)
# Let's find the QaidaPage definition for pageNumber 14, 15, 16, 17
for p_num in [14, 15, 16, 17]:
    # Find block starting with pageNumber: p_num
    idx = code.find(f'pageNumber: {p_num}')
    if idx == -1:
        continue
    # Find enclosing QaidaPage
    start = code.rfind('QaidaPage(', 0, idx)
    # Find next QaidaPage
    end = code.find('QaidaPage(', idx)
    if end == -1:
        end = len(code)
    
    page_block = code[start:end]
    print(f"\n==================== CODE PAGE {p_num} (Book Page {p_num+1}) ====================")
    
    # Extract rows
    rows = page_block.split('QaidaRow(')[1:]
    for r_idx, r in enumerate(rows):
        if 'headerLessonTitle:' in r:
            print(f"  Row {r_idx+1}: [HEADER]")
            continue
        
        # Split into QaidaCell
        cells = r.split('QaidaCell(')[1:]
        cell_texts = []
        for cell in cells:
            # Check direct text: '...'
            m_text = re.search(r'text:\s*[\'"]([^\'"]+)[\'"]', cell)
            if m_text:
                cell_texts.append(m_text.group(1))
            else:
                # segments
                segs = re.findall(r'QaidaSegment\([\'"]([^\'"]+)[\'"]', cell)
                cell_texts.append("".join(segs))
        print(f"  Row {r_idx+1}: {' | '.join(cell_texts)}")

