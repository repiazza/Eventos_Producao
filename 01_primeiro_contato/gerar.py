"""Execute python gerar.py com Python 3.11+, Pillow 13, openpyxl 3.1.5 e
DejaVu Sans (Regular e Bold). Sobrescreve as mídias e planilhas do piloto.
"""
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
EX = ROOT / 'exercicio'
MEDIA = ROOT / 'midias'
source = (ROOT.parent / 'cenario_ficticio/contexto.md').read_text()
base, exercise = source.split('## Exercício EX01')


def rows(section):
    data = []
    for line in section.splitlines():
        if line.startswith('| ') and not line.startswith('| Item'):
            item, n, unit, note = map(str.strip, line.strip('|').split('|'))
            data.append((item, int(n), unit, note))
    return data


def workbook(path, data, simulated=False):
    book = Workbook()
    sheet = book.active
    sheet.title = 'Simulação didática' if simulated else 'Materials'
    sheet.freeze_panes = 'A2'
    label = 'Simulação didática' if simulated else 'Dados fictícios'
    book.properties.title = label + ' · International Live Experience'
    sheet.oddFooter.center.text = book.properties.title
    sheet.sheet_view.showGridLines = False
    header = ('Item', 'Quantidade', 'Unidade', 'Observações') if simulated else (
        'Item', 'Quantity', 'Unit', 'Notes')
    for col, width in zip('ABCD', (29, 20, 16, 49)):
        sheet.column_dimensions[col].width = width
    for i, values in enumerate([header, *data], 1):
        sheet.append(values)
        sheet.row_dimensions[i].height = 31
        for c in sheet[i]:
            c.font = Font(name='Calibri', size=12, bold=i == 1,
                          color='FFFFFF' if i == 1 else '183347')
            c.fill = PatternFill('solid', fgColor='215F60' if i == 1 else
                                 ('EFF6F5' if i % 2 == 0 else 'FFFFFF'))
            c.alignment = Alignment(horizontal='center' if c.column in (2, 3)
                                    else 'left', vertical='center', indent=0)
    sheet.auto_filter.ref = sheet.dimensions
    sheet.sheet_properties.pageSetUpPr.fitToPage = True
    sheet.page_setup.orientation = 'landscape'
    sheet.page_setup.fitToWidth = 1
    book.save(path)
    reopened = load_workbook(path)
    assert reopened.sheetnames == [sheet.title]
    assert list(reopened.active.values) == [header, *data]


workbook(ROOT / 'planilha_base.xlsx', rows(base))
workbook(EX / 'planilha_ex1.xlsx', rows(exercise))
review = [
    ('Grade de isolamento', 6, 'm', 'Barreiras temporárias nos bastidores'),
    ('Mesa dobrável', 6, 'un.', 'Apoio nos bastidores'),
    ('Cadeira', 24, 'un.', 'Apoio nos bastidores'),
    ('Rádio', 8, 'un.', 'Equipe de bastidores'),
    ('Placa de acesso', 4, 'un.', 'Acesso restrito'),
]
workbook(EX / 'planilha_ex1_revisao.xlsx', review, True)

INK, TEAL, GRAY, RED = '#182F42', '#09665F', '#475E70', '#9B381F'
RULE, PALE = '#CEDDDC', '#EDF6F4'
PROMPT = 'Traduza esta planilha para português.'


def text(x, y, s, size=46, color=INK, bold=False, end=1780):
    font = ImageFont.truetype('DejaVuSans' + ('-Bold' if bold else '') + '.ttf', size)
    assert x + font.getlength(s) <= end, (s, x + font.getlength(s))
    draw.text((x, y), s, font=font, fill=color, anchor='lm')


def page(unit, title, note, step=0, count=0):
    global draw, image
    image = Image.new('RGB', (1920, 1080), 'white')
    draw = ImageDraw.Draw(image)
    text(140, 100, f'01.{unit:02}    /    PRIMEIRO CONTATO', 32, TEAL, True)
    text(1150, 100, 'International Live Experience', 32, GRAY)
    draw.line((140, 161, 1780, 161), RULE, 3)
    text(140, 265, title, 68, INK, True)
    text(140, 867, note, 39, TEAL, True)
    draw.line((140, 950, 1780, 950), RULE, 3)
    text(140, 1008, 'Dados fictícios   ·   Representação ilustrativa', 31, GRAY)
    if count:
        for i in range(count):
            x = 1240 + i * 70
            draw.rectangle((x, 1003, x + 54, 1012), TEAL if i < step else RULE)
        text(1640, 1008, f'{step} / {count}', 33, TEAL, True)


def save(name):
    image.save(MEDIA / ('01.' + name + '.png'))


def strip(y, label, value, color=TEAL):
    draw.rectangle((140, y, 1779, y + 158), '#FFF2ED' if color == RED else PALE)
    draw.rectangle((140, y, 148, y + 158), color)
    text(188, y + 40, label, 31, color, True)
    text(188, y + 105, value, 45, end=1750)


def table(data):
    for i, row in enumerate(data):
        y = 382 + i * 99
        if not i:
            draw.rectangle((140, y, 1780, y + 99), PALE)
        draw.line((140, y + 99, 1780, y + 99), RULE, 2)
        for x, end, cell in zip((170, 635, 925, 1140), (620, 910, 1120, 1770), row):
            text(x, y + 50, str(cell), 37 if not i else 40,
                 TEAL if not i else INK, not i, end)


page(1, 'Uma lista em inglês para a equipe local',
     'A equipe precisa da lista em português, com as mesmas quantidades.')
table([('Item', 'Quantity', 'Unit', 'Notes'), *rows(base)[:3]])
save('01')

page(2, 'O que a inteligência artificial faz?',
     'A IA pode errar. Confira o arquivo antes de repassá-lo à equipe.')
strip(385, 'SOLICITAÇÃO', 'Você entrega a lista e explica o que a equipe precisa.')
strip(590, 'RESULTADO', 'A IA interpreta o pedido e pode gerar uma tradução.')
text(140, 805, 'É como delegar a um assistente, mas a IA não tem consciência.', 37, GRAY)
save('02')

page(3, 'ChatGPT no computador',
     'Os controles podem mudar de posição conforme a versão.')
strip(375, 'RESPOSTA DA IA   ·   EXEMPLO', 'Aqui está a lista traduzida para a equipe.')
draw.rounded_rectangle((140, 600, 1780, 760), 38, outline=GRAY, width=3)
text(185, 680, '+  Anexos', 40, TEAL, True)
text(520, 680, 'Campo de mensagem', 42, GRAY)
draw.rounded_rectangle((1410, 630, 1745, 730), 50, TEAL)
text(1460, 680, 'Enviar  ↑', 43, 'white', True)
save('03')

page(4, 'O que é um prompt?', 'Um pedido curto pode bastar quando a tarefa é clara.')
text(140, 425, 'É a solicitação que você faz à IA, como um briefing para a equipe.', 46)
strip(550, 'SEU PEDIDO', PROMPT)
save('04')

page(5, 'Antes de enviar um arquivo real',
     'Prefira dados fictícios ou uma cópia só com os dados necessários.')
for i, (key, question) in enumerate([
        ('Autorização', 'Posso compartilhar este arquivo com a ferramenta?'),
        ('Sigilo', 'Há dados pessoais ou condições confidenciais?'),
        ('Necessidade', 'Quais informações a tarefa realmente exige?')]):
    y = 440 + i * 133
    text(140, y, key, 43, TEAL, True)
    text(570, y, question, 42)
    draw.line((140, y + 65, 1780, y + 65), RULE, 2)
save('05_privacidade')

original = ('ORIGINAL', 'Fence     ·     200 m')
wrong = ('TRADUÇÃO SIMULADA   ·   QUANTIDADE ALTERADA', 'Grade de isolamento     ·     20 m', RED)
correct = ('TRADUÇÃO CONFERIDA   ·   QUANTIDADE PRESERVADA', 'Grade de isolamento     ·     200 m')
page(7, 'A tradução parece correta. E a medida?',
     'Mesmo com um bom pedido, a IA pode errar. Faltam 180 m nesta versão.')
strip(390, *original)
strip(590, *wrong)
save('07')


def sequence(unit, states):
    frames = []
    for i, (title, top, bottom, note) in enumerate(states, 1):
        page(unit, title, note, i, len(states))
        strip(390, *top)
        strip(590, *bottom)
        frames.append(image.quantize(256, dither=Image.Dither.NONE))
    frames[0].save(MEDIA / f'01.{unit:02}.gif', save_all=True,
                   append_images=frames[1:], loop=0, duration=10000, disposal=1)


file = ('ANEXO', 'planilha_base.xlsx')
request = ('SUA MENSAGEM', PROMPT)
reply = ('RESPOSTA SIMULADA', 'Preparei a versão em português.')
download = ('ARQUIVO NA RESPOSTA', '↓   materiais_pt.xlsx')
sequence(1, [
    ('Anexe a lista fictícia', ('CHATGPT NO COMPUTADOR', '+   Selecionar arquivo'), file,
     'Nesta demonstração, usamos apenas os dados fictícios do evento.'),
    ('Peça a tradução', file, request, 'Confira o anexo e envie a mensagem.'),
    ('Receba a planilha', reply, download,
     'A resposta e o nome do arquivo podem variar. Confira o resultado.'),
])
sequence(5, [
    ('Selecione o arquivo', ('CAMPO DE MENSAGEM', '+   Adicionar arquivo'),
     ('NO COMPUTADOR', 'planilha_base.xlsx'), 'Use o arquivo fictício do módulo.'),
    ('Confira o anexo antes de enviar', file,
     ('CAMPO DE MENSAGEM', 'Traduza para português e devolva em XLSX.'),
     'Com o arquivo anexado e o pedido escrito, selecione Enviar.'),
    ('Localize o arquivo na resposta', ('PEDIDO ENVIADO', 'Traduza para português e devolva em XLSX.'),
     reply, 'Procure o link da planilha junto à resposta da IA.'),
    ('Baixe a planilha', reply, download,
     'Selecione o link do arquivo e localize a cópia salva no computador.'),
    ('Abra a cópia em um editor de planilhas', ('ARQUIVO BAIXADO', 'materiais_pt.xlsx'),
     ('TRECHO DA PLANILHA ABERTA', 'Palco     ·     1 un.     ·     Palco principal'),
     'Confirme que a lista abre e compare as 12 linhas com o original.'),
])
literal = ('RESPOSTA SIMULADA', 'Fence   →   Cerca')
context = ('VOCÊ   ·   NA MESMA CONVERSA', 'É um evento. São barreiras temporárias no perímetro.')
sequence(6, [
    ('Comece com o termo em inglês', file, ('VOCÊ', 'Como traduzir “Fence”?'),
     'Observe como a interpretação muda com o contexto.'),
    ('Avalie a primeira sugestão', ('VOCÊ', 'Como traduzir “Fence”?'), literal,
     '“Cerca” é uma tradução possível. O que a equipe vai instalar?'),
    ('Acrescente o contexto de produção', literal, context,
     'Use a nota do item para esclarecer a função da barreira.'),
    ('Confira a nova sugestão', context,
     ('RESPOSTA SIMULADA', 'Neste caso, sugiro “grade de isolamento”.'),
     'A escolha depende do uso previsto. Confirme o sentido com a equipe.'),
])
fix = ('VOCÊ', 'Corrija a grade para 200 m e preserve os demais dados.')
sequence(8, [
    ('Confira a medida na fonte', original, ('NOTA DO ORIGINAL', 'Temporary perimeter barriers'),
     'Localize o mesmo item na planilha traduzida.'),
    ('Identifique a diferença', original, wrong, 'A unidade continua em metros, mas a quantidade mudou.'),
    ('Peça uma correção específica', wrong, fix, 'Solicite uma nova cópia da planilha.'),
    ('Abra a nova versão', fix, ('RESPOSTA SIMULADA', 'Corrigi a quantidade.   ↓   materiais_rev.xlsx'),
     'Baixe o arquivo. A confirmação da IA, sozinha, não comprova o ajuste.'),
    ('Compare novamente com o original', original, correct,
     'Os 200 m estão corretos. Confira também as outras linhas e notas.'),
])
