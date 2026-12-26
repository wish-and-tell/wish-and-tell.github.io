import sys; sys.path.insert(0, 'tests')
from flow import run, shot, answer_all
import mock_ai
bad=[]
def ck(c,m): print(' ok ' if c else ' FAIL',m); c or bad.append(m)
on=lambda pg: pg.locator('button.opt[aria-pressed=true]').all_inner_texts()
q=lambda pg: pg.locator('.qtext').inner_text()
nxt=lambda pg:(pg.locator('div.bar button').last.click(),pg.wait_for_timeout(200))
bk=lambda pg:(pg.locator('div.bar button').first.click(),pg.wait_for_timeout(300))
def f(pg):
    pg.locator('button.mode').nth(2).click(); pg.wait_for_timeout(300); pg.locator('input').first.fill('Тест'); pg.get_by_role('button',name='Начать').click(); pg.wait_for_timeout(500)
    pg.locator('button.opt').nth(0).click(); pg.locator('button.opt').nth(2).click(); q1,a1=q(pg),on(pg); nxt(pg)
    pg.locator('button.opt').nth(1).click(); pg.locator('.own input').fill('мой текст'); q2,a2=q(pg),on(pg)
    bk(pg); ck(q(pg)==q1 and on(pg)==a1,'Назад: ответ 1 на месте'); nxt(pg)
    ck(q(pg)==q2 and on(pg)==a2,'вперёд: выбор на 2 сохранился'); ck(pg.locator('.own input').input_value()=='мой текст','набранный текст сохранился')
    pg.go_back(); pg.wait_for_timeout(300); ck(q(pg)==q1 and on(pg)==a1,'кнопка телефона: вопрос 1'); pg.go_forward(); pg.wait_for_timeout(300); ck(q(pg)==q2 and on(pg)==a2,'кнопка телефона вперёд')
    pg.reload(); pg.wait_for_timeout(700); ck(q(pg)==q2 and on(pg)==a2 and pg.locator('.own input').input_value()=='мой текст','перезагрузка')
    pg.go_back(); pg.wait_for_timeout(300); ck(q(pg)==q1,'после перезагрузки телефонное назад'); nxt(pg)
    pg.locator('header.top button').first.click(); pg.wait_for_timeout(400); ck(pg.url.endswith('#/'),'на главной'); pg.locator('button.note-card').filter(has_text='Продолжить').click(); pg.wait_for_timeout(400); ck(q(pg)==q2 and on(pg)==a2,'выход и «Продолжить»')
    pg.locator('button.opt[aria-pressed=true]').first.click(); pg.locator('.own input').fill(''); ck(pg.locator('div.bar button').last.is_disabled(),'снял выбор: Дальше неактивна'); pg.locator('button.opt').nth(3).click()
    while pg.locator('button.opt').count() and not pg.locator('.wish-step').count(): 
        if not on(pg): pg.locator('button.opt').first.click()
        last,al=q(pg),on(pg); nxt(pg)
    ck(pg.locator('.wish-step').count()==1,'последний шаг'); pg.locator('.own input').fill('Лампа'); pg.locator('.own button').click(); pg.wait_for_timeout(150); bk(pg); ck(q(pg)==last and on(pg)==al,'назад с последнего шага'); nxt(pg); ck(on(pg)==['Лампа'],'пожелание сохранилось')
    pg.go_back(); pg.wait_for_timeout(300); pg.go_forward(); pg.wait_for_timeout(300); ck(pg.locator('.wish-step').count()==1,'вперёд к пожеланию')
    nxt(pg); pg.wait_for_timeout(900); ck('#/result/' in pg.url,'результат '+pg.url[-20:])
    g=pg.evaluate("Object.values(JSON.parse(localStorage.getItem('wt:data')).games)[0]"); ck(len(g['ans'])==len(g['qs']) and all(g['ans']) and 'draft' not in g and 'wishes' not in g,'все ответы на месте'); ck([g['qs'][0]['opts'][i]['t'] for i in g['ans'][0]['sel']]==a1,'ответ 1 верный')
    n=0
    while '#/result/' in pg.url and n<4: pg.go_back(); pg.wait_for_timeout(500); n+=1
    ck(n==1,f'назад с результата за {n}: {pg.url[-14:]}')
print('== self'); run(f)
def ch(pg):
    pg.goto('http://localhost:8765/#/new/challenge'); pg.wait_for_timeout(400); i=pg.locator('input').first; i.fill('Тест'); pg.locator('button.lamp').last.click(); pg.wait_for_timeout(500)
    pg.locator('button.opt').nth(1).click(); nxt(pg); pg.locator('button.opt').nth(2).click(); bk(pg); ck(len(on(pg))==1,'вызов: назад'); nxt(pg); ck(len(on(pg))==1,'вызов: выбор сохранён')
    while pg.locator('button.opt').count():
        if not on(pg): pg.locator('button.opt').first.click()
        nxt(pg)
    pg.wait_for_timeout(700); ck('#/result/' in pg.url,'вызов: результат')
print('== challenge'); run(ch)
def ai(pg):
    f(pg)
print('== self + AI'); run(ai,mock_ai=mock_ai.install,storage=mock_ai.STORAGE)
print('FAILED' if bad else 'ALL OK',bad)
