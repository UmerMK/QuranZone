import re

with open('lib/screens/qaida_nooraniyah_screen.dart', 'r', encoding='utf-8') as f:
    content = f.read()

# Let's extract the QaidaPage blocks for Lesson 11
pages = content.split('QaidaPage(')
print(f"Total QaidaPage blocks: {len(pages)}")

for i, p in enumerate(pages):
    if 'الحَادِي عَشَرَ' in p or 'الحادي عشر' in p or 'Conclusion of Lesson 11' in p:
        # Get pageNumber
        m_page = re.search(r'pageNumber:\s*(\d+)', p)
        page_num = m_page.group(1) if m_page else f"unknown (index {i})"
        print(f"\n==================== PAGE {page_num} ====================")
        
        # Find all QaidaRow
        rows = p.split('QaidaRow(')[1:]
        for r_idx, row in enumerate(rows):
            # Check if header
            if 'isHeader: true' in row or 'headerLessonTitle:' in row:
                m_title = re.search(r'headerLessonTitle:\s*[\'"]([^\'"]+)[\'"]', row)
                t = m_title.group(1) if m_title else 'HEADER'
                print(f"  Row {r_idx+1}: [HEADER] {t}")
                continue
            
            # Find cells
            cells = re.findall(r'QaidaCell\((.*?)\)', row, re.DOTALL)
            row_texts = []
            for c in cells:
                m_text = re.search(r'text:\s*[\'"]([^\'"]+)[\'"]', c)
                if m_text:
                    row_texts.append(m_text.group(1))
                else:
                    # check segments
                    segs = re.findall(r'QaidaSegment\([\'"]([^\'"]+)[\'"]', c)
                    if segs:
                        row_texts.append("".join(segs))
                    else:
                        row_texts.append("?")
            print(f"  Row {r_idx+1}: {' | '.join(row_texts)}")

