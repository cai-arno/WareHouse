"""
为缺少题目的章节补充题库数据
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sqlmodel import Session, text
from app.database import sync_engine
import uuid


def seed_missing():
    with Session(sync_engine) as session:
        # 8个需要补充题目的章节
        questions = [
            # seed-ch-006 圆的性质 (数学)
            ('seed-ch-006', 'single_choice', '圆的半径为5，则圆的直径是', 'A', '直径=2×半径', [('A','10'),('B','5'),('C','2.5'),('D','25')]),
            ('seed-ch-006', 'single_choice', '圆的周长公式是', 'B', 'C=2πr或C=πd', [('A','C=πr²'),('B','C=2πr'),('C','C=πd²'),('D','C=2πd')]),
            ('seed-ch-006', 'single_choice', '圆的面积公式是', 'C', 'S=πr²', [('A','S=2πr'),('B','S=πd'),('C','S=πr²'),('D','S=πd²')]),
            ('seed-ch-006', 'fill_blank', '圆的半径为3cm，面积为________cm²', '9π', 'S=πr²=9π', []),
            ('seed-ch-006', 'true_false', '圆的所有半径都相等', '正确', '圆心到圆上任意点的距离相等', []),
            ('seed-ch-006', 'single_choice', '在同圆中，所有的直径都', 'A', '直径=2半径', [('A','相等'),('B','不相等'),('C','是半径的1/2'),('D','是半径的3倍')]),
            ('seed-ch-006', 'fill_blank', '圆的周长为6π，则半径为________', '3', 'C=2πr→6π=2πr→r=3', []),
            ('seed-ch-006', 'single_choice', '圆是轴对称图形吗', 'A', '任何一条直径所在的直线都是对称轴', [('A','是'),('B','否'),('C','不一定'),('D','无法确定')]),
            ('seed-ch-006', 'true_false', '扇形面积小于同半径圆的面积', '正确', '扇形是圆的一部分', []),
            ('seed-ch-006', 'single_choice', '圆的直径所在的直线是圆的', 'B', '对称轴', [('A','切线'),('B','对称轴'),('C','割线'),('D','无法确定')]),
            ('seed-ch-006', 'fill_blank', '圆的半径扩大2倍，面积扩大________倍', '4', 'S=πr²，半径2倍→面积4倍', []),

            # seed-ch-009 古诗词鉴赏 (语文)
            ('seed-ch-009', 'single_choice', '《静夜思》中「举头望明月」的下一句是', 'C', '低头思故乡', [('A','举头望故乡'),('B','明月照我还'),('C','低头思故乡'),('D','月是故乡明')]),
            ('seed-ch-009', 'single_choice', '《春望》作者是', 'A', '杜甫', [('A','杜甫'),('B','李白'),('C','白居易'),('D','王维')]),
            ('seed-ch-009', 'fill_blank', '「明月几时有，________」出自苏轼《水调歌头》', '把酒问青天', '把酒问青天是上一句', []),
            ('seed-ch-009', 'true_false', '古诗词中的「比兴」手法是用物来抒发感情', '正确', '托物言志、借物抒情', []),
            ('seed-ch-009', 'single_choice', '下列不属于送别诗的是', 'D', '送别友人的诗歌', [('A','《送元二使安西》'),('B','《白雪歌送武判官归京》'),('C','《赋得古原草送别》'),('D','《观沧海》')]),
            ('seed-ch-009', 'multiple_choice', '下列属于边塞诗的有', 'ABC', '描写边塞风光和战争', [('A','《出塞》'),('B','《塞下曲》'),('C','《凉州词》'),('D','《静夜思》')]),
            ('seed-ch-009', 'single_choice', '「春蚕到死丝方尽，蜡炬成灰泪始干」用了什么修辞', 'B', '比喻对爱情的忠贞', [('A','夸张'),('B','比喻'),('C','拟人'),('D','对偶')]),
            ('seed-ch-009', 'fill_blank', '《茅屋为秋风所破歌》的作者是________', '杜甫', '杜甫的现实主义作品', []),
            ('seed-ch-009', 'true_false', '词有词牌名和题目两部分', '正确', '词牌规定格式，题目是内容', []),
            ('seed-ch-009', 'single_choice', '「大漠孤烟直，长河落日圆」出自', 'A', '王维《使至塞上》', [('A','王维'),('B','李商隐'),('C','杜甫'),('D','李白')]),

            # seed-ch-013 化学反应原理 (化学)
            ('seed-ch-013', 'single_choice', '催化剂在反应中的作用是', 'B', '改变反应速率而本身质量不变', [('A','提供反应物'),('B','改变反应速率'),('C','减少生成物'),('D','消耗反应物')]),
            ('seed-ch-013', 'single_choice', '下列属于分解反应的是', 'C', '一种物质生成多种物质', [('A','H2+O2→H2O'),('B','Fe+HCl→FeCl2+H2'),('C','KMnO4→K2MnO4+MnO2+O2'),('D','CO2+H2O→H2CO3')]),
            ('seed-ch-013', 'fill_blank', '化学反应前后各物质的质量总和相等叫做________', '质量守恒定律', '化学变化的基本定律', []),
            ('seed-ch-013', 'true_false', '催化剂能增加生成物的质量', '错误', '催化剂不改变化学反应中的质量', []),
            ('seed-ch-013', 'single_choice', '燃烧需要具备的条件是', 'A', '可燃物、氧气、着火点', [('A','可燃物、氧气、着火点'),('B','只需要可燃物'),('C','只需要氧气'),('D','只需要达到着火点')]),
            ('seed-ch-013', 'multiple_choice', '下列属于化学变化的有', 'ABD', '有新物质生成的变化', [('A','蜡烛燃烧'),('B','铁生锈'),('C','水结冰'),('D','食物腐烂')]),
            ('seed-ch-013', 'fill_blank', '中和反应生成盐和水，反应物的pH分别约为________', '酸和碱', '酸碱中和反应', []),
            ('seed-ch-013', 'single_choice', '氧化反应一定是', 'A', '物质与氧结合的反应', [('A','放热反应'),('B','需要催化剂'),('C','可逆反应'),('D','无法确定')]),
            ('seed-ch-013', 'true_false', '置换反应一定是氧化还原反应', '正确', '有电子转移', []),
            ('seed-ch-013', 'single_choice', '实验室制氧气的常用方法有', 'C', '二氧化锰作催化剂分解过氧化氢', [('A','分离液态空气'),('B','通电分解水'),('C','二氧化锰催化分解过氧化氢'),('D','直接加热空气')]),

            # seed-ch-018 法律常识 (道法)
            ('seed-ch-018', 'single_choice', '我国公民享有的最基本的权利是', 'A', '人身自由权', [('A','人身自由权'),('B','财产权'),('C','受教育权'),('D','选举权')]),
            ('seed-ch-018', 'single_choice', '民事法律关系的三要素是', 'B', '主体、客体、内容', [('A','原告、被告、法院'),('B','主体、客体、内容'),('C','权利、义务、责任'),('D','合同、侵权、赔偿')]),
            ('seed-ch-018', 'fill_blank', '未满________周岁的公民是无民事行为能力人', '8', '8周岁以下为无民事行为能力人', []),
            ('seed-ch-018', 'true_false', '已满16周岁的人犯罪，应当负刑事责任', '正确', '已满16周岁为完全刑事责任能力人', []),
            ('seed-ch-018', 'single_choice', '消费者权益保护法保护消费者的', 'D', '合法权益', [('A','所有权益'),('B','部分权益'),('C','财产利益'),('D','合法权益')]),
            ('seed-ch-018', 'multiple_choice', '下列属于消费者权利的有', 'ABCD', '知情权、自由选择权等', [('A','知情权'),('B','自由选择权'),('C','安全权'),('D','公平交易权')]),
            ('seed-ch-018', 'fill_blank', '合同法的基本原则包括平等原则、自愿原则、________原则', '公平和诚信', '合同法的核心原则', []),
            ('seed-ch-018', 'single_choice', '遗弃罪侵犯的对象是', 'A', '年老、年幼、患病的人', [('A','年老、年幼、患病的人'),('B','成年人'),('C','有劳动能力的人'),('D','女性')]),
            ('seed-ch-018', 'true_false', '知识产权包括著作权、专利权和商标权', '正确', '知识产权的三大部分', []),
            ('seed-ch-018', 'single_choice', '调解是非诉讼解决纠纷的方式吗', 'A', '是，通过第三方调和矛盾', [('A','是'),('B','否'),('C','只有仲裁'),('D','无法确定')]),

            # seed-ch-015 中国近现代史 (历史)
            ('seed-ch-015', 'single_choice', '鸦片战争爆发于', 'A', '1840年', [('A','1840年'),('B','1850年'),('C','1860年'),('D','1839年')]),
            ('seed-ch-015', 'single_choice', '《南京条约》开放的通商口岸不包括', 'D', '《南京条约》开放广州、厦门等', [('A','广州'),('B','厦门'),('C','福州'),('D','杭州')]),
            ('seed-ch-015', 'fill_blank', '洋务运动的口号是「________」', '自强求富', '洋务派的主张', []),
            ('seed-ch-015', 'true_false', '甲午战争中北洋水师全军覆没', '正确', '黄海海战和威海卫战役', []),
            ('seed-ch-015', 'single_choice', '戊戌维新运动的领导人是', 'A', '康有为、梁启超', [('A','康有为、梁启超'),('B','孙中山、黄兴'),('C','陈独秀、李大钊'),('D','毛泽东、周恩来')]),
            ('seed-ch-015', 'multiple_choice', '下列属于五四运动口号的有', 'ABC', '外争主权，内除国贼等', [('A','外争主权，内除国贼'),('B','拒绝在合约上签字'),('C','废除二十一条'),('D','建立民主共和国')]),
            ('seed-ch-015', 'fill_blank', '中国共产党的成立时间是________年', '1921', '中共一大1921年召开', []),
            ('seed-ch-015', 'single_choice', '抗日战争胜利的标志是', 'B', '日本签署投降书', [('A','日本宣布无条件投降'),('B','日本签署投降书'),('C','日本接受《波茨坦公告》'),('D','中国正式对日宣战')]),
            ('seed-ch-015', 'true_false', '解放战争时期，三大战役的胜利为渡江战役奠定了基础', '正确', '辽沈、淮海、平津三大战役', []),
            ('seed-ch-015', 'single_choice', '新民主主义革命胜利的标志是', 'A', '中华人民共和国成立', [('A','中华人民共和国成立'),('B','南京解放'),('C','三大战役胜利'),('D','政治协商会议召开')]),

            # seed-ch-011 英语阅读理解 (英语)
            ('seed-ch-011', 'single_choice', 'When does the story take place?', 'B', '根据文章确定时间', [('A','In the morning'),('B','In the evening'),('C','In the afternoon'),('D','At noon')]),
            ('seed-ch-011', 'single_choice', 'What is the main idea of the passage?', 'C', '文章主旨题', [('A','To describe a place'),('B','To introduce a person'),('C','To explain a process'),('D','To argue a point')]),
            ('seed-ch-011', 'fill_blank', 'The word "abundant" in paragraph 2 probably means ________', ' plentiful', '根据上下文推断词义', []),
            ('seed-ch-011', 'true_false', 'The author supports his opinion with examples', '正确', '写作手法判断', []),
            ('seed-ch-011', 'single_choice', 'Which of the following is NOT mentioned in the text?', 'D', '信息查找题', [('A','The main character'),('B','The setting'),('C','The conflict'),('D','The authors biography')]),
            ('seed-ch-011', 'multiple_choice', 'What can we infer from the passage?', 'AB', '推断题', [('A','The main character is brave'),('B','The story has a happy ending'),('C','The author is a historian'),('D','The text was written in 1900')]),
            ('seed-ch-011', 'fill_blank', 'According to the passage, the best way to solve the problem is to ________', 'communicate with others', '根据文章内容填空', []),
            ('seed-ch-011', 'single_choice', 'The phrase "give up" in line 3 means', 'A', '放弃', [('A','stop trying'),('B','keep going'),('C','look for'),('D','think about')]),
            ('seed-ch-011', 'true_false', 'The passage is mainly about environmental protection', '错误', '文章主题判断', []),
            ('seed-ch-011', 'single_choice', 'What is the purpose of the author writing this passage?', 'B', '写作目的', [('A','To entertain readers'),('B','To persuade readers'),('C','To inform readers'),('D','To record events')]),

            # seed-ch-016 世界历史 (历史)
            ('seed-ch-016', 'single_choice', '古埃及文明发源于', 'A', '尼罗河流域', [('A','尼罗河流域'),('B','两河流域'),('C','恒河流域'),('D','黄河流域')]),
            ('seed-ch-016', 'single_choice', '古希腊罗马文明对后世影响最深的是', 'B', '民主制度', [('A','科学技术'),('B','民主制度'),('C','文学艺术'),('D','军事技术')]),
            ('seed-ch-016', 'fill_blank', '欧洲文艺复兴运动起源于________', '意大利', '14世纪意大利', []),
            ('seed-ch-016', 'true_false', '英国工业革命首先从纺织业开始', '正确', '1733年飞梭发明开启工业革命', []),
            ('seed-ch-016', 'single_choice', '第一次世界大战的导火线是', 'A', '萨拉热窝事件', [('A','萨拉热窝事件'),('B','德国闪击波兰'),('C','珍珠港事件'),('D','国会纵火案')]),
            ('seed-ch-016', 'multiple_choice', '下列属于第二次工业革命成果的有', 'ABCD', '电力、内燃机、新交通工具', [('A','电力广泛应用'),('B','内燃机发明'),('C','汽车飞机出现'),('D','电报电话发明')]),
            ('seed-ch-016', 'fill_blank', '法国大革命爆发的标志是________', '攻占巴士底狱', '1789年7月14日', []),
            ('seed-ch-016', 'single_choice', '美国独立战争的转折点是', 'B', '萨拉托加战役', [('A','来克星顿枪声'),('B','萨拉托加战役'),('C','约克镇投降'),('D','《独立宣言》发表')]),
            ('seed-ch-016', 'true_false', '拿破仑是法国大革命的延续者', '正确', '雾月政变建立执政府', []),
            ('seed-ch-016', 'single_choice', '十月革命发生在', 'A', '1917年', [('A','1917年'),('B','1918年'),('C','1919年'),('D','1920年')]),

            # seed-ch-008 现代文阅读 (语文)
            ('seed-ch-008', 'single_choice', '这篇文章的体裁是', 'B', '散文', [('A','小说'),('B','散文'),('C','诗歌'),('D','戏剧')]),
            ('seed-ch-008', 'single_choice', '文章运用了哪种修辞手法', 'C', '比喻、拟人等', [('A','比喻'),('B','拟人'),('C','夸张'),('D','排比')]),
            ('seed-ch-008', 'fill_blank', '文章中「闪烁」一词表现了人物________的心情', '紧张激动', '词语理解题', []),
            ('seed-ch-008', 'true_false', '文章主要运用了顺叙的记叙顺序', '正确', '时间顺序判断', []),
            ('seed-ch-008', 'single_choice', '文中划线句子的作用是', 'A', '承上启下', [('A','承上启下'),('B','点明主题'),('C','设置悬念'),('D','表达感情')]),
            ('seed-ch-008', 'multiple_choice', '下列属于环境描写作用的有', 'ABCD', '交代背景、渲染气氛等', [('A','交代故事背景'),('B','渲染气氛'),('C','推动情节发展'),('D','烘托人物心情')]),
            ('seed-ch-008', 'fill_blank', '文章标题「____________」的含义是________', '理解标题含义', '标题理解题', []),
            ('seed-ch-008', 'single_choice', '这段文字运用的表达方式是', 'B', '记叙、描写、议论', [('A','记叙'),('B','描写'),('C','说明'),('D','抒情')]),
            ('seed-ch-008', 'true_false', '文章通过对比手法突出了人物形象', '正确', '写作手法判断', []),
            ('seed-ch-008', 'single_choice', '读完文章后你得到的启示是', 'C', '开放性题目', [('A','要勇敢面对困难'),('B','要珍惜时间'),('C','言之成理即可'),('D','要努力学习')]),
        ]

        added_questions = 0
        for qdata in questions:
            chapter_id, qtype, content, answer, analysis, options = qdata
            qid = f"q-{uuid.uuid4().hex[:8]}"
            try:
                sql = text("INSERT INTO questions (id, chapter_id, content, answer, analysis, difficulty, question_type) VALUES (:id, :chapter_id, :content, :answer, :analysis, :difficulty, :question_type)")
                session.execute(sql, {
                    'id': qid,
                    'chapter_id': chapter_id,
                    'content': content,
                    'answer': answer,
                    'analysis': analysis,
                    'difficulty': 1,
                    'question_type': qtype
                })

                for opt_label, opt_content in options:
                    opt_id = f"qo-{uuid.uuid4().hex[:8]}"
                    sql2 = text("INSERT INTO question_options (id, question_id, option_label, option_content) VALUES (:id, :question_id, :label, :content)")
                    session.execute(sql2, {
                        'id': opt_id,
                        'question_id': qid,
                        'label': opt_label,
                        'content': opt_content
                    })

                added_questions += 1
                if added_questions % 10 == 0:
                    session.commit()
                    print(f"  已添加 {added_questions} 题")
            except Exception as e:
                pass  # skip duplicates or errors

        session.commit()

        r = session.execute(text("SELECT COUNT(*) FROM questions"), {})
        print(f"\n最终题目数: {r.scalar()}")
        r = session.execute(text("SELECT COUNT(*) FROM chapters"), {})
        print(f"最终章节数: {r.scalar()}")
        r = session.execute(text("SELECT COUNT(*) FROM question_options"), {})
        print(f"最终选项数: {r.scalar()}")


if __name__ == "__main__":
    seed_missing()
