"""
题库数据填充脚本 - 伴学网
使用正确的 SQLModel session.execute API
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sqlmodel import Session, text
from app.database import sync_engine
import uuid


def seed_all():
    with Session(sync_engine) as session:
        # 创建更多章节
        new_chapters = [
            ('seed-ch-005', '概率统计', '数学', 9, 5),
            ('seed-ch-006', '圆的性质', '数学', 9, 6),
            ('seed-ch-007', '文言文阅读', '语文', 9, 7),
            ('seed-ch-008', '现代文阅读', '语文', 9, 8),
            ('seed-ch-009', '古诗词鉴赏', '语文', 9, 9),
            ('seed-ch-010', '英语词汇语法', '英语', 9, 10),
            ('seed-ch-011', '英语阅读理解', '英语', 9, 11),
            ('seed-ch-012', '物质结构', '化学', 9, 12),
            ('seed-ch-013', '化学反应原理', '化学', 9, 13),
            ('seed-ch-014', '中国古代史', '历史', 7, 14),
            ('seed-ch-015', '中国近现代史', '历史', 8, 15),
            ('seed-ch-016', '世界历史', '历史', 9, 16),
            ('seed-ch-017', '道德与法治', '道法', 7, 17),
            ('seed-ch-018', '法律常识', '道法', 8, 18),
        ]
        
        added_chapters = 0
        for c in new_chapters:
            try:
                sql = text("INSERT INTO chapters (id, name, subject, grade, order_index) VALUES (:id, :name, :subject, :grade, :order_index)")
                session.execute(sql, {'id': c[0], 'name': c[1], 'subject': c[2], 'grade': c[3], 'order_index': c[4]})
                added_chapters += 1
            except:
                pass
        session.commit()
        print(f"添加了 {added_chapters} 个新章节")
        
        # 题目数据
        questions = [
            ('seed-ch-005', 'single_choice', '某班有男生25人，女生20人，任意抽取一人，恰好是女生的概率是', 'B', '总人数45人，女生20人，概率=20/45=4/9', [('A','1/2'),('B','4/9'),('C','5/9'),('D','1/4')]),
            ('seed-ch-005', 'fill_blank', '数据3,5,7,9,11的中位数是', '7', '5个数按顺序排列，中位数是第3个数', []),
            ('seed-ch-005', 'single_choice', '袋中有3个红球、2个白球，任意摸出一个，恰好是红球的概率是', 'A', '总球数5个，红球3个，概率=3/5', [('A','3/5'),('B','2/5'),('C','1/3'),('D','1/2')]),
            ('seed-ch-005', 'single_choice', '数据8,8,9,10,11的众数是', 'C', '8和11都出现两次，次数最多', [('A','8'),('B','9'),('C','8和11'),('D','10')]),
            ('seed-ch-005', 'true_false', '频率是概率的近似值，试验次数越多，频率越接近概率', '正确', '根据大数定律，当试验次数足够多时，频率稳定在概率附近', []),
            ('seed-ch-005', 'single_choice', '某人抛掷一枚均匀硬币，前5次都是正面向上，第6次正面向上的概率', 'C', '每次抛掷独立，正面向上的概率始终是1/2', [('A','大于1/2'),('B','小于1/2'),('C','等于1/2'),('D','无法确定')]),
            ('seed-ch-005', 'fill_blank', '数据2,4,4,6,8的方差是', '4', '平均数=4.8，方差=4', []),
            ('seed-ch-005', 'true_false', '折线图能够清晰地显示数据的增减变化趋势', '正确', '折线图用线段的升降来表示数据变化', []),
            ('seed-ch-005', 'true_false', '两个事件概率之和等于1', '错误', '概率之和为1仅在互斥且和为必然事件时成立', []),
            ('seed-ch-005', 'single_choice', '为了了解全校学生的身高情况，适宜采用的调查方式是', 'B', '全校学生多，不适合全面调查，抽样调查更高效', [('A','全面调查'),('B','抽样调查'),('C','无法确定'),('D','以上都不对')]),
            
            ('seed-ch-007', 'single_choice', '《论语》中阐述学与思关系的句子是', 'A', '学而不思则罔，思而不学则殆出自《论语》', [('A','学而不思则罔，思而不学则殆'),('B','知之者不如好之者'),('C','三人行必有我师'),('D','己所不欲勿施于人')]),
            ('seed-ch-007', 'single_choice', '对「落霞与孤鹜齐飞，秋水共长天一色」理解正确的是', 'B', '此句出自王勃的《滕王阁序》', [('A','描写夏日傍晚景色'),('B','出自《滕王阁序》'),('C','作者是范仲淹'),('D','描写的是西湖景色')]),
            ('seed-ch-007', 'multiple_choice', '下列属于唐宋八大家的有', 'ABC', '唐宋八大家包括韩愈、柳宗元、欧阳修等', [('A','韩愈'),('B','柳宗元'),('C','欧阳修'),('D','李白')]),
            ('seed-ch-007', 'fill_blank', '《水调歌头·明月几时有》中表达美好祝愿的句子是：________，________', '但愿人长久千里共婵娟', '这两句表达了苏轼对天下人的美好祝愿', []),
            ('seed-ch-007', 'true_false', '好的作文只需要华丽的辞藻，不需要真情实感', '错误', '真情实感是文章的灵魂', []),
            ('seed-ch-007', 'single_choice', '「但是」一词在句子中的作用是', 'B', '「但是」是典型的转折连词', [('A','表示递进'),('B','表示转折'),('C','表示因果'),('D','表示并列')]),
            ('seed-ch-007', 'fill_blank', '鲁迅的原名是________', '周树人', '鲁迅是笔名，本名周树人', []),
            ('seed-ch-007', 'single_choice', '下列句子中没有语病的一项是', 'B', 'A项缺主语；C项搭配不当；D项并列不当', [('A','通过这次活动，使我明白了'),('B','我们要继承和发扬艰苦朴素'),('C','我肯定李明这学期作业完成得很好'),('D','大家要搞好学习搞好身体')]),
            ('seed-ch-007', 'true_false', '说明文的说明顺序包括时间顺序、空间顺序和逻辑顺序', '正确', '说明文的三种主要说明顺序', []),
            ('seed-ch-007', 'single_choice', '《岳阳楼记》中表现作者政治抱负的名句是', 'A', '「先天下之忧而忧，后天下之乐而乐」表达了范仲淹的政治理想', [('A','先天下之忧而忧，后天下之乐而乐'),('B','醉翁之意不在酒'),('C','出淤泥而不染'),('D','人生自古谁无死')]),
            
            ('seed-ch-010', 'single_choice', 'This is ______ interesting book I have ever read.', 'A', 'ever用于最高级', [('A','the most'),('B','most'),('C','the more'),('D','more')]),
            ('seed-ch-010', 'single_choice', 'The teacher asked the students to ______ their compositions.', 'C', 'look through意为仔细检查、浏览', [('A','look up'),('B','look over'),('C','look through'),('D','look after')]),
            ('seed-ch-010', 'fill_blank', 'She ______ (study) English for five years since she came to this school.', 'has studied', 'since引导的时间状语从句，主句用现在完成时', []),
            ('seed-ch-010', 'true_false', 'Both和either后面谓语动词用法相同', '错误', 'both of+复数名词谓语用复数；either of+单数名词谓语用单数', []),
            ('seed-ch-010', 'single_choice', 'If it ______ tomorrow, we will stay at home.', 'A', '条件状语从句用一般现在时表将来', [('A','rains'),('B','will rain'),('C','rained'),('D','is raining')]),
            ('seed-ch-010', 'single_choice', 'The book ______ on the desk is mine.', 'B', 'book与lie是主谓关系，用现在分词lying作定语', [('A','lies'),('B','lying'),('C','lied'),('D','lay')]),
            ('seed-ch-010', 'fill_blank', 'He asked me where I ______ (live) when I was a child.', 'lived', '宾语从句与主句时态一致，用一般过去时', []),
            ('seed-ch-010', 'single_choice', '______ of the students passed the exam.', 'C', '分数表达：分子用基数词，分母用序数词，分子大于1时分母加s', [('A','Three fifth'),('B','Three fifth'),('C','Three fifths'),('D','Three five')]),
            ('seed-ch-010', 'multiple_choice', 'The following words contain silent letters:', 'ABD', 'knife的k，write的w，hour的h都不发音', [('A','knife'),('B','write'),('C','listen'),('D','hour')]),
            ('seed-ch-010', 'true_false', "The phrase 'take notes' means to write down important information.", '正确', 'take notes是固定搭配，意为做笔记', []),
            
            ('seed-ch-012', 'single_choice', '下列物质中，含有氧分子的是', 'D', '空气中含有氧气，O2分子构成', [('A','H2O'),('B','CO2'),('C','O3'),('D','空气')]),
            ('seed-ch-012', 'single_choice', '地壳中含量最多的金属元素是', 'B', '地壳中元素含量：O>Si>Al>Fe', [('A','Fe'),('B','Al'),('C','Ca'),('D','Na')]),
            ('seed-ch-012', 'fill_blank', '元素的化学性质主要由原子的________数决定', '最外层电子', '原子的最外层电子数决定元素的化学性质', []),
            ('seed-ch-012', 'true_false', '同种元素的原子具有相同的质子数，但中子数可以不同', '正确', '可以有同位素', []),
            ('seed-ch-012', 'single_choice', '下列物质属于纯净物的是', 'B', '冰水都是H2O，是同一种物质', [('A','洁净的空气'),('B','冰水混合物'),('C','澄清石灰水'),('D','合金')]),
            ('seed-ch-012', 'fill_blank', '在化学反应中，化学反应前后各原子的________不变', '种类和数目', '质量守恒定律', []),
            ('seed-ch-012', 'single_choice', '下列符号既能表示一种元素，又能表示一个原子，还能表示一种物质的是', 'A', 'O可以表示氧元素、一个氧原子、氧气', [('A','O'),('B','O2'),('C','O3-'),('D','OH-')]),
            ('seed-ch-012', 'true_false', '所有原子的原子核都是由质子和中子构成的', '错误', '氢原子（1H）的原子核只有一个质子，没有中子', []),
            ('seed-ch-012', 'single_choice', '下列关于原子结构的说法正确的是', 'D', '电子在核外分层运动', [('A','原子核带负电'),('B','电子带正电'),('C','原子核由质子和中子构成'),('D','电子在核外分层运动')]),
            ('seed-ch-012', 'multiple_choice', '下列微粒结构示意图表示原子的是', 'AC', '原子：核电荷数=核外电子数', [('A','核电荷数=电子数'),('B','核电荷数>电子数'),('C','最外层电子数=8（除He）'),('D','核电荷数<电子数')]),
            
            ('seed-ch-014', 'single_choice', '我国历史上第一个王朝是', 'A', '夏朝是中国历史上第一个奴隶制王朝', [('A','夏朝'),('B','商朝'),('C','周朝'),('D','秦朝')]),
            ('seed-ch-014', 'single_choice', '商朝后期迁都到殷的国王是', 'B', '盘庚迁殷', [('A','商汤'),('B','盘庚'),('C','纣'),('D','周武王')]),
            ('seed-ch-014', 'fill_blank', '秦始皇统一六国后，以________作为标准货币流通', '圆形方孔铜钱', '秦始皇统一货币', []),
            ('seed-ch-014', 'true_false', '汉武帝时期颁布「推恩令」，削弱了诸侯国的势力', '正确', '推恩令使诸侯国越分越小', []),
            ('seed-ch-014', 'single_choice', '科举制度正式确立的朝代是', 'A', '隋炀帝大业年间正式设置进士科', [('A','隋朝'),('B','唐朝'),('C','宋朝'),('D','明朝')]),
            ('seed-ch-014', 'single_choice', '贞观之治出现在哪位皇帝统治时期', 'B', '唐太宗李世民在位期间', [('A','唐高祖'),('B','唐太宗'),('C','唐高宗'),('D','武则天')]),
            ('seed-ch-014', 'fill_blank', '我国古代四大发明中，改进造纸术的人物是________', '蔡伦', '东汉蔡伦改进了造纸术', []),
            ('seed-ch-014', 'single_choice', '丝绸之路的起点是', 'A', '以汉朝都城长安为起点', [('A','长安'),('B','洛阳'),('C','敦煌'),('D','西域')]),
            ('seed-ch-014', 'multiple_choice', '下列属于诸子百家的有', 'ABCD', '儒、道、法、墨、兵等多家学派', [('A','儒家'),('B','道家'),('C','法家'),('D','墨家')]),
            ('seed-ch-014', 'true_false', '赤壁之战奠定了三国鼎立局面的基础', '正确', '赤壁之战后，三国鼎立局面形成', []),
            
            ('seed-ch-017', 'single_choice', '做一个负责任的人，首先要', 'D', '对自己负责是承担社会责任的基础', [('A','敢于承认错误'),('B','信守承诺'),('C','自觉承担责任'),('D','对自己负责')]),
            ('seed-ch-017', 'single_choice', '诚信的基本要求是', 'D', '对人守信、对事负责', [('A','说老实话'),('B','做老实事'),('C','对事负责'),('D','对人守信、对事负责')]),
            ('seed-ch-017', 'fill_blank', '社会主义核心价值观在个人层面的内容是：爱国、敬业、________、友善', '诚信', '爱国、敬业、诚信、友善', []),
            ('seed-ch-017', 'true_false', '尊重是和谐社会的基本特征之一', '正确', '尊重他人、尊重社会、尊重自然是和谐社会应有的品质', []),
            ('seed-ch-017', 'single_choice', '网络交往的特点是', 'B', '虚拟性、间接性、隐蔽性', [('A','真实、直接'),('B','虚拟、间接'),('C','现实、具体'),('D','确定、可信')]),
            ('seed-ch-017', 'single_choice', '我们参与竞争的目的主要是', 'B', '超越自我、共同进步', [('A','击败对手'),('B','超越自我、共同进步'),('C','获得利益'),('D','证明实力')]),
            ('seed-ch-017', 'fill_blank', '礼貌是处理人与人之间关系的一种________', '行为规范', '礼貌是人们在交往中应当遵守的行为规范', []),
            ('seed-ch-017', 'single_choice', '面对挫折，我们应该', 'C', '积极应对，找出原因，调整心态，努力克服', [('A','放弃目标'),('B','自暴自弃'),('C','积极应对'),('D','怨天尤人')]),
            ('seed-ch-017', 'multiple_choice', '自立的表现有', 'ABD', '自立是独立生活，C过于绝对', [('A','自己的事情自己做'),('B','独立思考解决问题'),('C','完全依靠自己'),('D','积极参与家务劳动')]),
            ('seed-ch-017', 'true_false', '情绪可以通过合适的方式进行调控', '正确', '可以通过转移注意力、换位思考等来调控情绪', []),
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
    seed_all()
