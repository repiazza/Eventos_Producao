"""Execute python gerar.py com Python 3.11+, Pillow 13, openpyxl 3.1.5 e
DejaVu Sans (Regular e Bold). Use --revisao para gerar apenas as seis mídias revisadas.
Sem opções, sobrescreve as mídias e planilhas do piloto.
"""
import argparse
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from PIL import Image, ImageDraw, ImageFont

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--revisao', action='store_true')
revision = parser.parse_args().revisao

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
    if revision:
        return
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
            x = 1590 - (count - i) * 70
            draw.rectangle((x, 1003, x + 54, 1012), TEAL if i < step else RULE)
        text(1640, 1008, f'{step} / {count}', 33, TEAL, True)


def save(name):
    if revision and name not in ('02', '03'):
        return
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

page(2, 'O que é inteligência artificial?',
     'Assim como ao delegar a um assistente, confira o resultado.')
text(140, 397, 'Inteligência artificial (IA) é a capacidade de sistemas computacionais', 45)
text(140, 464, 'de realizar tarefas como interpretar textos e gerar respostas.', 45)
strip(553, 'NA PRODUÇÃO DE EVENTOS', 'A IA interpreta seu pedido e pode traduzir a lista de materiais.')
text(140, 780, 'A IA não tem consciência e pode cometer erros.', 39, GRAY)
save('02')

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


def box(x, y, right, bottom, fill='white', border=RULE, width=3):
    draw.rounded_rectangle((x, y, right, bottom), 20, fill, border, width)


def message(y, value, user=True):
    x = 330 if user else 140
    bg = PALE if user else '#F2F5F8'
    box(x, y, x + 1450, y + 98, bg, bg)
    text(x + 34, y + 49, 'Você' if user else 'IA', 35, TEAL if user else INK, True)
    text(x + 190, y + 49, value, 37, end=x + 1425)


def composer(value='', focus=''):
    box(140, 676, 1780, 800, border=GRAY)
    for x, right, label, key in [(158, 441, '+  Anexar', 'file'), (1500, 1762, 'Enviar ↑', 'send')]:
        active = focus == key
        box(x, 693, right, 783, TEAL if active else PALE, TEAL if active else PALE)
        text(x + 38, 738, label, 36, 'white' if active else TEAL, True)
    text(475, 738, value or 'Campo de mensagem', 37, INK if value else GRAY, end=1485)


page(3, 'Uma conversa no ChatGPT', 'Use o campo abaixo do histórico para continuar a conversa.')
text(140, 355, 'HISTÓRICO DA CONVERSA', 31, GRAY, True)
message(403, 'Como traduzir “Folding table”?')
message(528, 'Uma tradução possível é “mesa dobrável”.', False)
composer()
save('03')


def grid(y, label, data, marks=()):
    """Recorte de três colunas. Cada marca destaca a célula de quantidade."""
    bounds = (140, 650, 1230, 1500, 1780)
    for i, row in enumerate(data):
        top = y + i * 76
        for j, cell in enumerate((label if not i else '', *row)):
            left, right = bounds[j:j + 2]
            color = marks[i] if j == 2 and marks else None
            bg = '#FFEBE4' if color == RED else PALE if color or not j else 'white'
            draw.rectangle((left, top, right, top + 76), bg, RULE, 2)
            if color:
                draw.rectangle((left + 3, top + 3, right - 3, top + 73), outline=color, width=4)
            text(left + 24, top + 38, str(cell), 34 if not j else 39,
                 color or (TEAL if not j else INK), not j or bool(color), end=right - 10)


def sequence(unit, seconds, render):
    frames = []
    for step in range(1, len(seconds) + 1):
        render(step, len(seconds))
        frames.append(image.quantize(256, dither=Image.Dither.NONE))
    frames[0].save(MEDIA / f'01.{unit:02}.gif', save_all=True,
                   append_images=frames[1:], loop=0,
                   duration=[s * 1000 for s in seconds], disposal=1)


sample = [row[:3] for row in rows(base)[:2]]
translated = [('Grade de isolamento', 200, 'm'), ('Palco', 1, 'un.')]
filename = 'planilha_base.xlsx'
output = 'materiais_pt.xlsx'


def transfer(step, count, guided=False):
    notes = [
        'Escolha a planilha fictícia do evento e selecione Abrir.',
        'O nome acima da mensagem confirma qual arquivo será enviado.',
        'Confira o anexo e envie o pedido de tradução.',
        'O pedido e o anexo agora aparecem no histórico.',
        'Selecione Baixar na resposta. O nome do arquivo pode variar.',
        'Abra a cópia salva na pasta de downloads.',
        'Confira se a lista abre e compare as 12 linhas com o original.',
    ]
    title = 'Da lista em inglês à tradução' if guided else 'Do anexo à planilha aberta'
    action = [2, 3, 5, 7][step - 1] if guided else step
    note = notes[action - 1]
    if guided and step == 4:
        note = 'A lista mantém 200 m de grade e 1 palco. “pc” virou “un.”'
    page(1 if guided else 5, title, note, step, count)
    prompt = PROMPT if guided else 'Traduza para português e devolva em XLSX.'
    if action == 7:
        if guided:
            grid(385, 'ORIGINAL', sample, [TEAL, TEAL])
            grid(595, 'TRADUÇÃO', translated, [TEAL, TEAL])
        else:
            text(140, 418, output, 42, TEAL, True)
            table_y = 510
            grid(table_y, 'PLANILHA', [('Material', 'Qtd.', 'Unidade'), *translated])
        return
    if action != 6:
        composer(prompt if action == 3 else '', {1: 'file', 3: 'send'}.get(action))
    if action == 1:
        box(140, 378, 1370, 628, border=GRAY)
        text(180, 445, 'Selecionar arquivo', 38, INK, True)
        box(176, 500, 955, 590, PALE, TEAL)
        text(210, 545, '✓   ' + filename, 38, TEAL)
        box(990, 500, 1320, 590, TEAL, TEAL)
        text(1090, 545, 'Abrir', 37, 'white', True)
    elif action <= 3:
        box(140, 550, 885, 650, PALE, TEAL)
        text(175, 600, 'Anexo   ·   ' + filename, 37, TEAL, True, end=855)
    else:
        message(350, prompt)
        text(520, 490, 'Anexo   ·   ' + filename, 33, TEAL)
        if action >= 5:
            message(540, 'Planilha traduzida     ·     ' + output, False)
            box(1240, 546, 1570, 632, TEAL, TEAL)
            text(1280, 589, '↓   Baixar' if action == 5 else '✓   Salvo', 37, 'white', True)
            if action == 6:
                box(140, 685, 1768, 790, PALE, TEAL)
                text(180, 738, 'Downloads', 36, GRAY, True)
                text(960, 738, output + '    ·    Abrir arquivo', 35, TEAL, True)


sequence(1, [6, 7, 8, 13], lambda i, n: transfer(i, n, True))
sequence(5, [7, 6, 8, 5, 7, 7, 10], transfer)


def conversation(step, count):
    turns = [
        ('Como traduzir “Fence”?', 'Comece com o termo da lista de materiais.'),
        ('Uma possibilidade é “cerca”.', 'A primeira sugestão serve para o evento? Consulte a nota do item.'),
        ('É para um evento, com barreiras temporárias no perímetro.',
         'Acrescente o contexto na mesma conversa.'),
        ('Nesse contexto, sugiro “grade de isolamento”.',
         'A nova sugestão depende do uso previsto para a barreira.'),
    ]
    page(6, 'Uma conversa, mais contexto', turns[step - 1][1], step, count)
    for i, (value, _) in enumerate(turns[:step]):
        message(339 + 121 * i, value, i % 2 == 0)


def check(step, count):
    notes = [
        'Localize a quantidade e a unidade na lista em inglês.',
        'A tradução perdeu um zero. Faltam 180 m de grade.',
        'Indique o valor correto e peça uma nova versão.',
        'A resposta é uma afirmação da IA. Abra a nova planilha para conferir.',
        'A nova célula confirma os 200 m. Confira também as demais linhas.',
    ]
    page(8, 'Confira a quantidade na planilha', notes[step - 1], step, count)
    grid(349, 'ORIGINAL', sample[:1], [TEAL])
    if step >= 2:
        grid(436, 'ERRO NA TRADUÇÃO', [('Grade de isolamento', 20, 'm')], [RED])
    if step >= 3:
        message(536, 'Corrija a grade para 200 m e reenvie sem outras mudanças.')
    if step == 4:
        message(658, 'Corrigi a quantidade.    ↓   materiais_rev.xlsx', False)
    if step == 5:
        grid(670, 'NOVA VERSÃO   ✓', translated[:1], [TEAL])


sequence(6, [5, 7, 9, 10], conversation)
sequence(8, [6, 8, 9, 9, 11], check)
