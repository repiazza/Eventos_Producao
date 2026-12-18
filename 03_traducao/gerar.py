"""Execute python gerar.py com python-docx 1.2, Pillow 13, DejaVu Sans,
soffice e pdftoppm no PATH. Regenera os cinco DOCX e as oito mídias.
As miniaturas dependem das fontes e da versão local do LibreOffice.
"""
from io import BytesIO
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
MEDIA = ROOT / 'midias'
spec = (ROOT / 'especificacao.md').read_text()
INK, TEAL, GRAY, RED = '#182F42', '#09665F', '#475E70', '#9B381F'
RULE, PALE = '#CEDDDC', '#EDF6F4'


def data(header):
    lines = spec[spec.index('\n| ' + header + ' |')+1:].split('\n\n')[0].splitlines()
    return [[c.strip() for c in line.strip('|').split('|')] for line in lines[2:]]


def paragraph(doc, value, size=15, accent=False, before=0):
    p = doc.add_paragraph()
    fmt = p.paragraph_format
    fmt.space_before, fmt.space_after = Pt(before), Pt(6)
    fmt.line_spacing = 1.16
    font = p.add_run(value).font
    font.name, font.size, font.bold = 'DejaVu Sans', Pt(size), accent
    font.color.rgb = RGBColor.from_string((TEAL if accent else INK)[1:])


def document(name, title, blocks, table=None):
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.left_margin = sec.right_margin = Cm(2)
    doc.core_properties.title = title
    doc.core_properties.author = 'Eventos_Producao'
    paragraph(doc, '03    /    TRADUÇÃO CONTEXTUAL      ·      DADOS FICTÍCIOS', 11, True)
    paragraph(doc, title, 21, before=18)
    for label, value in blocks:
        paragraph(doc, label, 13, True, 20)
        paragraph(doc, value)
    if table:
        t = doc.add_table(rows=0, cols=4)
        t.style = 'Table Grid'
        t.autofit = False
        for col, w in zip(t.columns, [3, 5, 4, 5]):
            col.width = Cm(w)
        for i, values in enumerate(table):
            for cell, value in zip(t.add_row().cells, values):
                cell.text = value
                p = cell.paragraphs[0]
                p.paragraph_format.space_before = Pt(8)
                p.paragraph_format.space_after = Pt(8)
                f = p.runs[0].font
                f.name, f.size, f.bold = 'DejaVu Sans', Pt(12), not i
                f.color.rgb = RGBColor.from_string((TEAL if not i else INK)[1:])
                if not i:
                    bg = OxmlElement('w:shd')
                    bg.set(qn('w:fill'), PALE[1:])
                    cell._tc.get_or_add_tcPr().append(bg)
    buf = BytesIO()
    doc.save(buf)
    path = ROOT / (name + '.docx')
    with ZipFile(buf) as src, ZipFile(path, 'w') as dst:
        for key in src.namelist():
            dst.writestr(ZipInfo(key), src.read(key), compress_type=ZIP_DEFLATED)
    return Document(path)


rider = data('Referência')
texts = []
for col, lang in enumerate(['en', 'pt'], 1):
    blocks = [(r[0] if lang == 'pt' or r[0] != 'Nota' else 'Note', r[col]) for r in rider[1:]]
    doc = document('apoio/rider_' + lang, rider[0][col], blocks)
    values = [p.text for p in doc.paragraphs][1::2]
    assert values == [r[col] for r in rider]
    texts.append(values)
en, pt = texts
gloss = document('apoio/glossario_provisorio', 'International Live Experience — Glossário provisório',
                 [('Uso local', 'Confira o contexto antes de reutilizar uma escolha. Edite a tabela se a fonte mudar.')],
                 [['Original', 'Tradução adotada', 'Contexto de aplicação', 'Observação']] + data('Original'))
entry = [c.text for c in gloss.tables[0].rows[3].cells]
assert entry == ['load-in', 'entrada de equipamentos', 'Nota deste rider', 'Rever se o escopo mudar']
context = spec.split('**Contexto em português no original.** ')[1].splitlines()[0]
warning = 'A medida fictícia de circulação não constitui recomendação normativa ou de segurança.'
for col, file, title in [(1, 'trecho_ex3', 'Original'), (2, 'traducao_ex3_revisao', 'Tradução simulada para revisão')]:
    parts = [('Contexto', context)] if col == 1 else []
    parts.extend((r[0], r[col]) for r in data('ID'))
    document('exercicio/' + file, 'International Live Experience — ' + title,
             parts + [('EX03 · Uso didático', warning)])


def render(folder):
    docs = sorted(ROOT.glob('*/*.docx'))
    run(['soffice', '-env:UserInstallation=' + (folder / 'profile').as_uri(),
         '--headless', '--convert-to', 'pdf', '--outdir', folder, *docs], check=True)
    pages = {}
    for path in docs:
        run(['pdftoppm', '-scale-to', '900', '-png', folder / (path.stem + '.pdf'),
             folder / path.stem], check=True)
        files = list(folder.glob(path.stem + '-*.png'))
        assert len(files) == 1, files
        pages[path.stem] = Image.open(files[0]).convert('RGB')
    return pages


with TemporaryDirectory() as tmp:
    pages = render(Path(tmp))
def text(x, y, value, size=38, color=INK, bold=False, end=1780, marks=()):
    font = ImageFont.truetype('DejaVuSans' + ('-Bold' if bold else '') + '.ttf', size)
    assert x + font.getlength(value) <= end, (value, x + font.getlength(value), end)
    draw.text((x, y), value, font=font, fill=color, anchor='lm')
    for part in marks:
        start = value.index(part)
        left = x + font.getlength(value[:start])
        draw.line((left, y + 26, left + font.getlength(part), y + 26),
                  RED if color == RED else TEAL, 4)


def page(unit, title, note, step=0, count=0):
    global image, draw
    image = Image.new('RGB', (1920, 1080), 'white')
    draw = ImageDraw.Draw(image)
    text(140, 100, unit + '    /    TRADUÇÃO CONTEXTUAL', 30, TEAL, True, 1130)
    text(1150, 100, 'International Live Experience', 32, GRAY)
    for y in (161, 950):
        draw.line((140, y, 1780, y), RULE, 3)
    text(140, 257, title, 66, INK, True)
    text(140, 872, note, 38, TEAL, True)
    text(140, 1008, 'Dados fictícios   ·   Simulação didática', 31, GRAY)
    if count:
        for i in range(count):
            x = 1590 - (count - i) * 70
            draw.rectangle((x, 1003, x + 54, 1012), TEAL if i < step else RULE)
        text(1640, 1008, f'{step} / {count}', 33, TEAL, True)


def card(y, label, value, marks=(), error=False, x=140, size=39):
    color = RED if error else TEAL
    draw.rectangle((x, y, 1780, y+138), '#FFF2ED' if error else PALE)
    draw.rectangle((x, y, x+8, y+138), color)
    text(x+35, y+34, label, 30, color, True)
    text(x+35, y+91, value, size, RED if error else INK, end=1758, marks=marks)


def line(y, label, value, marks=()):
    text(140, y, label, 32, TEAL, True, 438)
    text(450, y, value, 36, marks=marks)


def gif(unit, title, states, render):
    frames = []
    for i, (_, note) in enumerate(states, 1):
        page(unit, title, note, i, len(states))
        render(i)
        frames.append(image.quantize(256, dither=Image.Dither.NONE))
    frames[0].save(MEDIA / (unit+'.gif'), save_all=True, append_images=frames[1:],
                   duration=[s*1000 for s, _ in states], loop=0, disposal=1)


def grid(y, rows, widths):
    for i, row in enumerate(rows):
        x = 140
        for item, width in zip(row, widths, strict=True):
            draw.rectangle((x, y, x+width, y+82), PALE if not i else 'white', RULE, 2)
            text(x+19, y+41, item, 34 if i else 31, INK if i else TEAL, not i, x+width-10)
            x += width
        y += 82


page('03.01–03.02', 'Stage pode indicar um lugar ou uma fase',
     'A primeira etapa da atividade não é o “primeiro palco”.')
line(351, 'Você', 'Traduza esta linha para a equipe local.')
grid(413, [('Item', 'Quantity', 'Unit', 'Notes'), ('Stage', '1', 'pc', 'Main performance stage'),
           ('Palco', '1', 'un.', 'Palco principal de apresentações')], [330, 230, 191, 889])
line(715, 'R-01', 'Main stage   →   Palco principal', ('Main stage',))
line(794, 'R-01', 'First stage of load-in   →   Primeira etapa da entrada de equipamentos', ('First stage',))
image.save(MEDIA / '03.01_03.02.png')


def fence(i):
    line(359, 'Planilha', 'Fence    /    200 m')
    if i >= 2:
        line(445, 'Notes', 'Temporary perimeter barriers', ('perimeter',))
    if i >= 3:
        line(532, 'Você', 'Traduza pela função indicada na nota.')
    value = 'Cerca — 200 m' if i < 3 else 'Barreira temporária de perímetro — 200 m'
    card(583, 'IA   /   Tradução inicial' if i < 3 else 'IA   /   Tradução contextual', value,
         ('Barreira temporária de perímetro',) if i >= 3 else ())
    if i == 4:
        line(780, 'R-02', 'Type to be confirmed   →   Tipo a confirmar')


gif('03.03', 'O que sabemos sobre a barreira?', [
    (6, '“Cerca” é uma possibilidade. Consulte a nota da planilha.'),
    (7, 'A nota indica a função temporária de delimitar o perímetro.'),
    (9, 'A descrição ficou mais precisa. O tipo físico ainda está em aberto.'),
    (12, 'Pergunte ao autor qual tipo de barreira está previsto para os 200 m.'),
], fence)

page('03.04', 'Confira medidas e referências',
     '1 pc equivale a 1 un. Os 200 m são os mesmos da planilha original.')
line(365, 'Você', 'Traduza preservando códigos, medidas e referências.')
grid(450, [('Recorte', 'Original', 'Tradução', 'Conferência'),
           ('R-01', '1 pc', '1 un.', '✓  Uma unidade'),
           ('R-01', 'access B', 'acesso B', '✓  Mesmo acesso'),
           ('R-02', '200 m', '200 m', '✓  Mesma medida')], [300, 410, 440, 490])
image.save(MEDIA / '03.04.png')

page('03.05', 'Dois públicos, a mesma condição',
     'A liberação é necessária. O documento não diz que ela já ocorreu.')
line(350, 'R-03', en[3], ('only after',))
card(410, 'Equipe técnica    /    Rider técnico    ·    R-03', pt[3], ('somente após',))
line(606, 'Você', 'Reescreva para a direção sem retirar requisitos.')
card(664, 'Direção    /    Requisitos técnicos    ·    R-03',
     'A equipe só pode entrar pelo acesso B depois que a produção autorizar.', ('depois que',))
image.save(MEDIA / '03.05.png')


def thumbnail(key, x):
    image.paste(pages[key].resize((330, 467)), (x, 331))
    draw.rectangle((x, 331, x+330, 798), outline=RULE, width=3)


def compare(i):
    if i in (1, 2, 8):
        thumbnail('rider_en', 140)
        if i < 3:
            card(365, 'Anexo   /   rider_en.docx', 'Traduza para português e devolva em DOCX.', x=540)
            if i == 2:
                card(580, 'IA   /   Arquivo recebido', '↓   rider_pt.docx      ·      Abrir documento', x=540)
        else:
            thumbnail('rider_pt', 1450)
            for j, key in enumerate(['Título e evento', 'R-01   Palco e acesso B', 'R-02   200 m, tipo a confirmar',
                                     'R-03   Liberação prévia', 'Nota   Entrada de equipamentos']):
                text(550, 380+j*90, '✓   '+key, 38, TEAL, True, 1420)
        return
    k = i-3
    for j, key in enumerate(['Título', 'R-01', 'R-02', 'R-03', 'Nota']):
        text(140, 399+j*85, ('→  ' if j == k else '    ')+key, 35, TEAL if j == k else GRAY, j == k)
    for y, label, value in [(345, 'rider_en.docx', en[k]), (586, 'rider_pt.docx', pt[k])]:
        draw.rectangle((365, y, 1780, y+209), PALE)
        text(405, y+40, label, 31, TEAL, True)
        font = ImageFont.truetype('DejaVuSans.ttf', 39)
        lines = ['']
        for word in value.split():
            if font.getlength(lines[-1]+word) > 1320:
                lines.append('')
            lines[-1] += word+' '
        assert len(lines) <= 2
        for n, content in enumerate(lines):
            text(405, y+104+n*61, content.strip(), 39)


gif('03.06', 'Abra e confira a tradução do rider', [
    (8, 'O pedido inclui o documento inteiro, inclusive a nota final.'),
    (6, 'Abra a cópia em português para conferir o conteúdo.'),
    (9, 'Compare os títulos e confirme que o evento é o mesmo.'),
    (15, 'Confira o palco, o acesso B e a duração da exigência.'),
    (11, 'Preserve os 200 m e a pendência sobre o tipo de barreira.'),
    (11, 'O acesso depende de liberação prévia pela produção.'),
    (10, 'A nota delimita o sentido de load-in usado em R-01.'),
    (10, 'Compare as duas páginas. Estão presentes as três referências e a nota.'),
], compare)


def guide(i):
    line(365, 'R-01', 'first stage of load-in')
    line(455, 'Nota', pt[4])
    if i >= 2:
        card(516, 'Você   /   Orientação neste rider', 'Use “entrada de equipamentos” para load-in, conforme a nota.')
    value = 'primeira etapa do load-in' if i < 3 else 'primeira etapa da entrada de equipamentos'
    line(749, 'Tradução', value, ('load-in' if i < 3 else entry[1],))


gif('03.07', 'Oriente a tradução pela nota do rider', [
    (9, 'O rascunho manteve load-in. A nota ajuda a explicar a operação.'),
    (9, 'Indique qual expressão a equipe deve encontrar neste documento.'),
    (10, 'A orientação vale neste contexto. Ela não treina o modelo.'),
], guide)


def reuse(i):
    if i < 3:
        line(366, 'R-01', 'primeira etapa da entrada de equipamentos', (entry[1],))
        if i == 1:
            card(521, 'Escolha para este rider', 'load-in    →    entrada de equipamentos')
        else:
            text(140, 477, 'glossario_provisorio.docx    /    Editando a entrada', 38, TEAL, True)
            grid(549, [('Original', 'Tradução adotada', 'Contexto', 'Observação'),
                       ('load-in', entry[1], entry[2], entry[3])], [205, 500, 340, 595])
        return
    line(353, 'Conversa', '+   Nova conversa    /    International Live Experience')
    if i >= 4:
        line(439, 'Anexo', 'glossario_provisorio.docx')
    if i >= 5:
        card(499, 'Você   /   Sinalização da mesma operação',
             'Use o glossário anexo para traduzir “Load-in area”.')
    if i >= 6:
        line(695, 'Glossário', entry[0]+'    →    '+entry[1]+'    /    '+entry[2])
        line(783, 'IA', 'Área de entrada de equipamentos', (entry[1],) if i == 7 else ())


gif('03.08', 'Leve o glossário para outra conversa', [
    (6, 'Registre a escolha e a nota que justifica seu uso.'),
    (11, 'Salve a linha na tabela editável. Revise-a se o escopo mudar.'),
    (6, 'Não conte com a retenção da orientação em uma nova conversa.'),
    (6, 'Anexe o glossário para fornecer a decisão anterior.'),
    (8, 'A placa identifica uma área da mesma operação descrita no rider.'),
    (9, 'Compare a tradução da placa com a entrada consultada.'),
    (8, 'Conferido · A expressão mantém o sentido local de load-in.'),
], reuse)


def audit(i):
    if i == 7:
        thumbnail('rider_pt', 140)
        card(368, 'R-02   /   Medida conferida', pt[2], x=520, size=36)
        card(594, 'R-03   /   Condição conferida', pt[3], x=520, size=34)
        return
    k = 2 if i <= 3 else 3
    fixed = i in (3, 6)
    bad = {2: pt[2].replace('200 m', '200 un.'), 3: 'Acesso da equipe por B liberado pela produção.'}
    marks = {2: ('200 m', '200 un.', '200 m'), 3: ('only after', 'liberado', 'somente após')}[k]
    card(345, f'Original    /    R-0{k}', en[k], (marks[0],))
    card(530, 'Cópia aberta   /   rider_pt.docx' if fixed else 'Tradução simulada   /   Erro para revisão',
         pt[k] if fixed else bad[k], (marks[2 if fixed else 1],), not fixed)
    if i in (2, 3, 5, 6):
        line(756, 'Você', 'Restaure a unidade original em R-02.' if k == 2 else
             'Restaure a condição de R-03 sem afirmar que houve liberação.')


gif('03.09', 'Confira a medida e o sentido da instrução', [
    (9, 'O valor 200 permaneceu. Qual unidade aparece no original?'),
    (7, 'Metros indicam extensão. A contagem de peças não foi informada.'),
    (9, 'A cópia corrigida registra 200 m e mantém o tipo a confirmar.'),
    (10, 'A tradução transformou uma condição em autorização concedida.'),
    (9, 'Peça o ajuste e abra a nova versão antes de aceitá-la.'),
    (10, 'O acesso B volta a depender da liberação prévia da produção.'),
    (12, 'Medida e condição conferidas. O tipo da barreira continua pendente.'),
], audit)
