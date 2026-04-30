#!/usr/bin/env python3
"""补全初一语数英题目"""
import sys
import os
sys.path.insert(0, '/home/arno/Object/bxw/backend')

from app.database import sync_session
from app.models.question import Question
from app.models.chapter import Chapter
import uuid

session = sync_session()

# 章节ID映射
chapter_questions = {
    'seed-ch-7y-shang': {
        'name': '七年级上语文',
        'subject': '语文',
        'grade': 7,
        'type': 'single_choice',
        'questions': [
            {
                'content': '下列词语中加点字的注音完全正确的一项是（    ）',
                'options': [
                    {'label': 'A', 'content': '干涸（hé）'},
                    {'label': 'B', 'content': '阔绰（chuò）'},
                    {'label': 'C', 'content': '殷红（yīn）'},
                    {'label': 'D', 'content': '瞥见（piē）'},
                ],
                'answer': 'D',
                'analysis': 'A项“干涸”应读gān hé；B项“阔绰”应读kuò chuò；C项“殷红”应读yān hóng；D项正确。'
            },
            {
                'content': '下列句子中没有语病的一项是（    ）',
                'options': [
                    {'label': 'A', 'content': '通过这次活动，使我深受启发'},
                    {'label': 'B', 'content': '同学们都要养成良好的卫生习惯'},
                    {'label': 'C', 'content': '为了防止不再发生交通事故，我们要注意安全'},
                    {'label': 'D', 'content': '把书皮撕了下来，桌上就剩下一堆残渣'},
                ],
                'answer': 'B',
                'analysis': 'A项缺主语，“通过”和“使”去掉其一；C项“防止”与“不”矛盾；D项语序不当。'
            },
            {
                'content': '《背影》的作者是_______',
                'answer': '朱自清',
                'analysis': '朱自清，现代著名散文家，《背影》选自《朱自清散文集》。'
            },
            {
                'content': '下列词语中书写完全正确的一项是（    ）',
                'options': [
                    {'label': 'A', 'content': '发人深省'},
                    {'label': 'B', 'content': '原形毕露'},
                    {'label': 'C', 'content': '再接再厉'},
                    {'label': 'D', 'content': '走投无路'},
                ],
                'answer': 'A',
                'analysis': 'B项“原形毕露”应为“原形毕露”；C项“再接再厉”应为“再接再厉”；D项正确。'
            },
            {
                'content': '对下面句子修辞手法的判断，正确的一项是（    ）\n“雨是最寻常的，一下就是三两天。”',
                'options': [
                    {'label': 'A', 'content': '比喻'},
                    {'label': 'B', 'content': '拟人'},
                    {'label': 'C', 'content': '夸张'},
                    {'label': 'D', 'content': '排比'},
                ],
                'answer': 'A',
                'analysis': '把雨比作三两天，体现雨的寻常特点，是比喻修辞。'
            },
        ]
    },
    'seed-ch-7y-xia': {
        'name': '七年级下语文',
        'subject': '语文',
        'grade': 7,
        'type': 'single_choice',
        'questions': [
            {
                'content': '下列词语中加点字的读音完全正确的一项是（    ）',
                'options': [
                    {'label': 'A', 'content': '倔强（juè）'},
                    {'label': 'B', 'content': '贮蓄（chǔ）'},
                    {'label': 'C', 'content': '黄晕（yùn）'},
                    {'label': 'D', 'content': '禅心（chán）'},
                ],
                'answer': 'C',
                'analysis': 'A项“倔”应读jué；B项“贮”应读zhù；D项“禅”应读chán，但此处读shàn。'
            },
            {
                'content': '下列句子中加点的成语使用恰当的一项是（    ）',
                'options': [
                    {'label': 'A', 'content': '他这种向困难低头的精神真是骇人听闻'},
                    {'label': 'B', 'content': '他终于拿起了笔，笔走龙蛇'},
                    {'label': 'C', 'content': '妈妈说得天花乱坠，他终于点头答应了'},
                    {'label': 'D', 'content': '他站在领奖台上，得意忘形'},
                ],
                'answer': 'B',
                'analysis': 'A项“骇人听闻”应用“令人发指”；C项“天花乱坠”比喻说话夸张不切实际；D项“得意忘形”贬义。'
            },
            {
                'content': '《假如生活欺骗了你》的作者是_______国的诗人',
                'answer': '俄',
                'analysis': '普希金，俄国诗人，《假如生活欺骗了你》选自《普希金诗集》。'
            },
        ]
    },
    'seed-ch-7s-shang': {
        'name': '七年级上数学',
        'subject': '数学',
        'grade': 7,
        'type': 'single_choice',
        'questions': [
            {
                'content': '如果向东走5米记作+5米，那么向西走3米应记作（    ）米',
                'options': [
                    {'label': 'A', 'content': '+3'},
                    {'label': 'B', 'content': '-3'},
                    {'label': 'C', 'content': '3'},
                    {'label': 'D', 'content': '±3'},
                ],
                'answer': 'B',
                'analysis': '正负数表示相反意义的量，向西走3米记作-3米。'
            },
            {
                'content': '计算：(-2)³ = ',
                'options': [
                    {'label': 'A', 'content': '6'},
                    {'label': 'B', 'content': '-6'},
                    {'label': 'C', 'content': '8'},
                    {'label': 'D', 'content': '-8'},
                ],
                'answer': 'D',
                'analysis': '(-2)³ = (-2)×(-2)×(-2) = -8。'
            },
            {
                'content': '一个数的绝对值是4，这个数是（    ）',
                'options': [
                    {'label': 'A', 'content': '4'},
                    {'label': 'B', 'content': '-4'},
                    {'label': 'C', 'content': '±4'},
                    {'label': 'D', 'content': '0'},
                ],
                'answer': 'C',
                'analysis': '绝对值等于4的数有4和-4。'
            },
            {
                'content': '解方程：2x + 3 = 7',
                'answer': 'x = 2',
                'analysis': '2x = 4, x = 2'
            },
            {
                'content': '下列各式中，计算结果正确的是（    ）',
                'options': [
                    {'label': 'A', 'content': 'a⁴ · a² = a⁸'},
                    {'label': 'B', 'content': 'a⁴ + a² = a⁶'},
                    {'label': 'C', 'content': '(a⁴)² = a⁸'},
                    {'label': 'D', 'content': 'a⁴ ÷ a² = a²'},
                ],
                'answer': 'C',
                'analysis': 'A项应为a⁶；B项不是同类项不能合并；D项应为a²。'
            },
        ]
    },
    'seed-ch-7s-xia': {
        'name': '七年级下数学',
        'subject': '数学',
        'grade': 7,
        'type': 'single_choice',
        'questions': [
            {
                'content': '在平面直角坐标系中，点P(3, -2)位于第______象限',
                'options': [
                    {'label': 'A', 'content': '一'},
                    {'label': 'B', 'content': '二'},
                    {'label': 'C', 'content': '三'},
                    {'label': 'D', 'content': '四'},
                ],
                'answer': 'D',
                'analysis': 'x>0, y<0，所以点在第四象限。'
            },
            {
                'content': '如果y = kx（k≠0），且x=2时y=6，那么k=______',
                'answer': '3',
                'analysis': '6 = k×2, k = 3'
            },
            {
                'content': '三角形的外角和是（    ）度',
                'options': [
                    {'label': 'A', 'content': '180'},
                    {'label': 'B', 'content': '360'},
                    {'label': 'C', 'content': '270'},
                    {'label': 'D', 'content': '90'},
                ],
                'answer': 'B',
                'analysis': '三角形的外角和等于360度。'
            },
            {
                'content': '不等式2x-1 > 5的解集是（    ）',
                'options': [
                    {'label': 'A', 'content': 'x > 2'},
                    {'label': 'B', 'content': 'x > 3'},
                    {'label': 'C', 'content': 'x < 2'},
                    {'label': 'D', 'content': 'x < 3'},
                ],
                'answer': 'B',
                'analysis': '2x > 6, x > 3'
            },
            {
                'content': '已知等腰三角形的一边长为4cm，另一边长为9cm，则它的周长是______cm',
                'answer': '22',
                'analysis': '等腰三角形两腰相等，4+4=8<9不能构成，9+9=18>4，周长=9+9+4=22cm。'
            },
        ]
    },
    'seed-ch-7e-shang': {
        'name': '七年级上英语',
        'subject': '英语',
        'grade': 7,
        'type': 'single_choice',
        'questions': [
            {
                'content': '— ______ is your name?\n— My name is Li Ming.',
                'options': [
                    {'label': 'A', 'content': 'What'},
                    {'label': 'B', 'content': 'How'},
                    {'label': 'C', 'content': 'Where'},
                    {'label': 'D', 'content': 'Who'},
                ],
                'answer': 'A',
                'analysis': '问句意思是“你叫什么名字？”，用What提问。'
            },
            {
                'content': 'There ______ a book and two pens on the desk.',
                'options': [
                    {'label': 'A', 'content': 'is'},
                    {'label': 'B', 'content': 'are'},
                    {'label': 'C', 'content': 'has'},
                    {'label': 'D', 'content': 'have'},
                ],
                'answer': 'A',
                'analysis': 'there be句型就近原则，a book是单数，用is。'
            },
            {
                'content': '— Nice to meet you!\n— ______',
                'options': [
                    {'label': 'A', 'content': 'Thank you'},
                    {'label': 'B', 'content': 'Nice to meet you too'},
                    {'label': 'C', 'content': 'Good morning'},
                    {'label': 'D', 'content': 'Hello'},
                ],
                'answer': 'B',
                'analysis': '对方说Nice to meet you，回答应说Nice to meet you too。'
            },
            {
                'content': '选出不同类的一项：apple, banana, orange, vegetable',
                'options': [
                    {'label': 'A', 'content': 'apple'},
                    {'label': 'B', 'content': 'banana'},
                    {'label': 'C', 'content': 'orange'},
                    {'label': 'D', 'content': 'vegetable'},
                ],
                'answer': 'D',
                'analysis': '前三个都是水果，vegetable是蔬菜。'
            },
            {
                'content': 'This is ______ book. It is ______ English book.',
                'options': [
                    {'label': 'A', 'content': 'a; an'},
                    {'label': 'B', 'content': 'an; a'},
                    {'label': 'C', 'content': 'a; a'},
                    {'label': 'D', 'content': 'an; an'},
                ],
                'answer': 'A',
                'analysis': 'book开头辅音用a，English开头元音用an。'
            },
        ]
    },
    'seed-ch-7e-xia': {
        'name': '七年级下英语',
        'subject': '英语',
        'grade': 7,
        'type': 'single_choice',
        'questions': [
            {
                'content': '— ______ did you go last weekend?\n— I went to the park.',
                'options': [
                    {'label': 'A', 'content': 'When'},
                    {'label': 'B', 'content': 'Where'},
                    {'label': 'C', 'content': 'What'},
                    {'label': 'D', 'content': 'How'},
                ],
                'answer': 'B',
                'analysis': '答句是地点，用Where提问。'
            },
            {
                'content': 'She ______ (read) a book every day.',
                'answer': 'reads',
                'analysis': '一般现在时，主语是第三人称单数，动词加s。'
            },
            {
                'content': 'There are some ______ (child) in the classroom.',
                'answer': 'children',
                'analysis': 'child的复数形式是children。'
            },
            {
                'content': '— Can you swim?\n— ______',
                'options': [
                    {'label': 'A', 'content': 'Yes, I can\'t'},
                    {'label': 'B', 'content': 'No, I can'},
                    {'label': 'C', 'content': 'Yes, I can'},
                    {'label': 'D', 'content': 'Yes, I don\'t'},
                ],
                'answer': 'C',
                'analysis': 'Can开头的一般疑问句，肯定回答Yes, I can，否定回答No, I can\'t。'
            },
            {
                'content': 'The book is ______ than that one.',
                'options': [
                    {'label': 'A', 'content': 'interesting'},
                    {'label': 'B', 'content': 'more interesting'},
                    {'label': 'C', 'content': 'most interesting'},
                    {'label': 'D', 'content': 'very interesting'},
                ],
                'answer': 'B',
                'analysis': '有than比较，用比较级more interesting。'
            },
        ]
    },
}

def add_question(chapter_id, content, answer, analysis, question_type='single_choice', options=None):
    q = Question(
        id=f'seed-{uuid.uuid4().hex[:12]}',
        content=content,
        answer=answer,
        analysis=analysis,
        difficulty=2,
        question_type=question_type,
        chapter_id=chapter_id,
    )
    session.add(q)
    session.flush()

    if options:
        from app.models.question import QuestionOption
        for opt in options:
            o = QuestionOption(
                id=f'seed-opt-{uuid.uuid4().hex[:12]}',
                question_id=q.id,
                option_label=opt['label'],
                option_content=opt['content']
            )
            session.add(o)

    return q

total_added = 0
for chapter_id, data in chapter_questions.items():
    print(f"Adding questions for {data['name']}...")
    for q_data in data['questions']:
        q = add_question(
            chapter_id,
            q_data['content'],
            q_data['answer'],
            q_data.get('analysis', ''),
            q_data.get('type', 'single_choice'),
            q_data.get('options')
        )
        total_added += 1
        print(f"  Added: {q.content[:30]}...")

session.commit()
print(f"\nTotal questions added: {total_added}")
