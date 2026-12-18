"""Execute python gerar.py com Pillow 13 e DejaVu Sans regular e negrito.
Regenera apenas as nove mídias de Comunicação e solicitações.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
MEDIA = ROOT / 'midias'
MEDIA.mkdir(exist_ok=True)
INK, TEAL, GRAY, RED = '#182F42', '#09665F', '#475E70', '#9B381F'
RULE, PALE = '#CEDDDC', '#EDF6F4'
SOURCE = 'A lista prevê 20 rádios para a equipe de operação. A disponibilidade não está informada.'
ASK = 'Peça a conferência da disponibilidade.'
QUESTION = 'Há 20 rádios disponíveis para a equipe de operação?'
DIRECT = 'Verifiquem a disponibilidade dos 20 rádios para a equipe de operação.'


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
    text(140, 100, unit + '    /    COMUNICAÇÃO E SOLICITAÇÕES', 30, TEAL, True, 1130)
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


def row(y, label, value, style='plain', marks=(), size=36):
    bg, color = {'plain': ('white', TEAL), 'user': (PALE, TEAL),
                 'draft': ('#F2F5F8', INK), 'error': ('#FFF2ED', RED)}[style]
    draw.rounded_rectangle((140, y-44, 1780, y+44), 16, bg, RULE if style == 'plain' else bg, 2)
    start = 530 if label.startswith('•') else 460
    text(166, y, label, 31, color, True, start - 20)
    text(start, y, value, size, RED if style == 'error' else INK, end=1755, marks=marks)


def source(marks=()):
    text(140, 361, SOURCE, 36, GRAY, marks=marks)


def document(y, label, value, marks=(), size=38):
    draw.rectangle((140, y, 1780, y+141), PALE)
    draw.rectangle((140, y, 148, y+141), TEAL)
    text(178, y+34, label, 32, TEAL, True)
    text(178, y+95, value, size, end=1750, marks=marks)


def save(name):
    image.save(MEDIA / f'{name}.png')


page('02.01–02.02', 'Dois pedidos curtos, dois objetivos',
     'Se a resposta atende ao objetivo, você pode encerrar a conversa.')
source()
row(462, 'Você', 'Crie um assunto curto.', 'user')
row(557, 'Assunto', 'Previsão de 20 rádios para a operação')
row(679, 'Você', ASK, 'user')
row(774, 'Mensagem', QUESTION)
save('02.01_02.02')

page('02.03', 'Quando o contexto faz diferença?',
     'Se há várias equipes, indicar quem usará os rádios evita dúvidas.')
for y, suffix in [(372, ''), (631, ' para a equipe de operação')]:
    marks = (suffix.strip(),) if suffix else ()
    text(162, y, 'Contexto', 31, GRAY, True)
    text(460, y, '20 rádios' + suffix, marks=marks)
    row(y+83, 'Você', ASK, 'user')
    text(162, y+168, 'IA', 31, TEAL, True)
    text(460, y+168, 'Há 20 rádios disponíveis' + suffix + '?', marks=marks)
save('02.03')

page('02.04', 'Quem vai receber a mensagem?',
     'A equipe recebe uma ação. A direção vê o que ainda falta confirmar.')
source()
text(140, 443, 'Você   ·   Adapte a mensagem para cada público.', 40, TEAL, True)
document(504, 'Para    /    Equipe técnica', DIRECT, ('Verifiquem',))
document(668, 'Para    /    Direção executiva',
         'A operação prevê 20 rádios. A disponibilidade ainda precisa ser verificada.',
         ('precisa ser verificada',))
save('02.04')

page('02.05', 'A mesma tarefa em um tom mais cordial',
     'A abertura mudou. A equipe continua com a mesma tarefa.')
text(140, 361, 'Para    /    Equipe técnica', 37, GRAY, True)
document(416, 'Versão direta', DIRECT, size=35)
text(140, 610, 'Você   ·   Deixe o pedido mais cordial.', 40, TEAL, True)
document(666, 'Versão cordial', 'Por favor, ' + DIRECT[0].lower() + DIRECT[1:], ('Por favor,',), 35)
save('02.05')

page('02.06', 'O que precisa ficar no resumo?',
     'Confira a quantidade, a equipe e o que ainda precisa de confirmação.')
document(341, 'Mensagem original', SOURCE, ('20 rádios', 'operação', 'não está informada'), 35)
row(558, 'Você', 'Encurte mantendo a quantidade, a equipe e a dúvida sobre disponibilidade.', 'user', size=34)
document(649, 'Versão curta', 'Operação prevê 20 rádios, com disponibilidade a verificar.',
         ('Operação', '20 rádios', 'a verificar'))
save('02.06')

page('02.07', 'Da mensagem corrida aos tópicos',
     'Os tópicos separam a previsão do que a lista deixa em aberto.')
document(341, 'Mensagem original', SOURCE, size=35)
row(553, 'Você', 'Organize em dois tópicos.', 'user')
row(676, '•  Previsão', '20 rádios para a equipe de operação', 'draft')
row(775, '•  Disponibilidade', 'Sem informação na lista', 'draft')
save('02.07')


def animate(unit, title, states, render):
    frames = []
    for step, (_, note) in enumerate(states, 1):
        page(unit, title, note, step, len(states))
        render(step)
        frames.append(image.quantize(256, dither=Image.Dither.NONE))
    frames[0].save(MEDIA / f'{unit}.gif', save_all=True, append_images=frames[1:],
                   loop=0, disposal=1, duration=[s * 1000 for s, _ in states])


def refine(step):
    source()
    requests = ['Resuma a mensagem.', 'Transforme em uma pergunta para a equipe técnica.',
                'Inclua um assunto.']
    for i, request in enumerate(requests[:step]):
        row(456 + i*92, 'Você', request, 'user' if step == i+1 else 'plain')
    if step == 3:
        text(165, 719, 'Assunto', 31, TEAL, True)
        text(460, 719, 'Rádios para a operação', 36, TEAL, True)
    row(789, 'Rascunho', 'Operação prevê 20 rádios. Disponibilidade a verificar.'
        if step == 1 else QUESTION, 'draft')


animate('02.08', 'Ajuste o rascunho na mesma conversa', [
    (10, 'O resumo preserva a previsão e a dúvida sobre disponibilidade.'),
    (9, 'Para uma conversa com a equipe, a pergunta já pode bastar.'),
    (11, 'Para um e-mail, acrescente o assunto e confira se a pergunta ficou igual.'),
], refine)


def clarify(step):
    source()
    turns = [('Você', 'Prepare a mensagem. Antes, pergunte o que precisa esclarecer.'),
             ('IA', 'Quem vai receber a mensagem e para quê?'),
             ('Você', 'A equipe técnica. Quero conferir a disponibilidade.'),
             ('IA', QUESTION)]
    for i, (label, value) in enumerate(turns[:step]):
        row(459+i*109, label, value, 'user' if label == 'Você' else 'draft')


animate('02.09', 'Quando vale pedir um esclarecimento?', [
    (9, 'A lista informa a necessidade. Quem deve receber a mensagem?'),
    (6, 'A IA pede duas escolhas que cabem a você.'),
    (7, 'Sua resposta define o leitor e o objetivo da comunicação.'),
    (10, 'Confira se a pergunta usa o contexto e deixa a disponibilidade em aberto.'),
], clarify)


def correct(step):
    source(('não está informada',))
    row(462, 'Você', 'Pergunte se os 20 rádios para a operação estão disponíveis.', 'user')
    if step >= 2:
        row(569, 'IA' if step == 2 else 'Sem respaldo',
            'Os 20 rádios para a operação estão reservados.',
            'draft' if step == 2 else 'error', ('reservados',) if step >= 3 else ())
    if step >= 4:
        row(676, 'Você', 'Retire a confirmação e pergunte se estão disponíveis.', 'user')
    if step == 5:
        row(783, 'IA · Revisão', QUESTION, 'draft', ('20 rádios disponíveis',))


animate('02.10', 'Um bom pedido também exige conferência', [
    (9, 'A lista prevê os rádios. O pedido é verificar a disponibilidade.'),
    (7, 'Compare a resposta com o pedido. O que a lista permite afirmar?'),
    (8, 'O número está certo, mas a lista não comprova reserva.'),
    (7, 'Peça a retirada da afirmação sem respaldo.'),
    (12, 'Conferido · A pergunta mantém os 20 rádios sem afirmar reserva.'),
], correct)
