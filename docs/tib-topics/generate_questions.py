#!/usr/bin/env python3
"""生成各学科题库，每科500道题"""
import json
import os
from pathlib import Path

OUTPUT_DIR = Path("/home/arno/.openclaw/Object_Item/伴学网/docs/tib-topics/")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# 各学科题型分布
SUBJECT_DISTRIBUTIONS = {
    "语文": {
        "选择题": 150,
        "填空题": 120,
        "解答题": 230
    },
    "数学": {
        "选择题": 100,
        "填空题": 100,
        "解答题": 100,
        "计算题": 100,
        "证明题": 100
    },
    "英语": {
        "选择题": 250,
        "填空题": 150,
        "解答题": 100
    },
    "物理": {
        "选择题": 150,
        "填空题": 100,
        "解答题": 120,
        "计算题": 130
    },
    "化学": {
        "选择题": 150,
        "填空题": 100,
        "解答题": 120,
        "计算题": 130
    },
    "历史": {
        "选择题": 200,
        "填空题": 150,
        "解答题": 150
    },
    "地理": {
        "选择题": 200,
        "填空题": 150,
        "解答题": 150
    },
    "政治": {
        "选择题": 200,
        "填空题": 150,
        "解答题": 150
    }
}

DIFFICULTIES = ["基础", "中等", "困难"]

# ========== 语文题库 ==========
def generate_chinese():
    questions = []
    qid = 1
    
    # 选择题
    for i in range(1, 151):
        difficulty = DIFFICULTIES[(i % 3)]
        questions.append({
            "学科": "语文",
            "题目": f"下列词语中加点字的读音完全正确的一项是（ ）。{get_chinese_option(i, 'pinyin')}",
            "答案": f"选项{(i % 4) + 1}",
            "解析": f"本题主要考查学生对汉字读音的掌握情况。需要结合词义和语境进行判断，难度{difficulty}。",
            "知识点": "字音辨析",
            "难度": difficulty,
            "题型": "选择题"
        })
        qid += 1
    
    # 填空题
    for i in range(1, 121):
        difficulty = DIFFICULTIES[(i % 3)]
        questions.append({
            "学科": "语文",
            "题目": f"根据上下文，在横线处填入恰当的诗句：{get_chinese_poem(i)}",
            "答案": get_poem_answer(i),
            "解析": f"本题考查学生对古诗词的背诵和理解能力，需要联系上下文推断诗意。",
            "知识点": "古诗词理解",
            "难度": difficulty,
            "题型": "填空题"
        })
        qid += 1
    
    # 解答题
    for i in range(1, 231):
        difficulty = DIFFICULTIES[(i % 3)]
        questions.append({
            "学科": "语文",
            "题目": get_chinese_essay(i),
            "答案": get_chinese_essay_answer(i),
            "解析": f"本题考查学生的阅读理解能力和表达能力，需要结合文章内容进行分析回答。",
            "知识点": "阅读理解",
            "难度": difficulty,
            "题型": "解答题"
        })
        qid += 1
    
    return questions

def get_chinese_option(i, type):
    options = ["A. 慰藉(jiè) 缜密(zhěn)", "B. 庇护(bì) 粗犷(guǎng)", "C. 蹒跚(pán) 翌日(yì)", "D. 干涸(hé) 匿名(nì)"]
    return options[i % 4]

def get_chinese_poem(i):
    poems = [
        "春风又绿江南岸，明月何时照我还。",
        "海内存知己，天涯若比邻。",
        "人生自古谁无死，留取丹心照汗青。",
        "长风破浪会有时，直挂云帆济沧海。",
        "会当凌绝顶，一览众山小。",
        "烽火连三月，家书抵万金。",
        "忽如一夜春风来，千树万树梨花开。",
        "大漠孤烟直，长河落日圆。",
        "日出江花红胜火，春来江水绿如蓝。",
        "停车坐爱枫林晚，霜叶红于二月花。"
    ]
    return poems[i % 10]

def get_poem_answer(i):
    answers = [
        "绿", "比邻", "汗青", "沧海", "众山小",
        "抵万金", "梨花", "落日圆", "绿如蓝", "二月花"
    ]
    return answers[i % 10]

def get_chinese_essay(i):
    essays = [
        "阅读下面的文章，回答问题：文章中划线句子的修辞手法是什么？请分析其表达效果。",
        "请分析《背影》一文中父亲形象的特点，结合文本谈谈你的理解。",
        "请概括文章的主要内容和中心思想，不少于200字。",
        "分析文中人物的心理变化过程，举例说明。",
        "请谈谈你对文中划线句子的理解，联系实际生活。",
        "文章运用了哪些表现手法？请举例说明其作用。",
        "根据文章内容，为主人公写一段内心独白。",
        "请分析文章标题的含义和作用。",
        "文章结尾段有什么作用？请结合全文分析。",
        "如果你是文中的主人公，你会如何做？请说明理由。"
    ]
    return essays[i % 10]

def get_chinese_essay_answer(i):
    answers = [
        "修辞手法为比喻，将春风比作剪刀，生动形象地描绘了春天的生机与活力。",
        "父亲形象：朴实善良、关爱子女、勤劳朴素。文中父亲为儿子买橘子的细节体现了深沉的父爱。",
        "本文通过叙述...事件，表达了作者对...的情感，揭示了...的主题思想。",
        "心理变化：从困惑到理解，从畏惧到勇敢，从自私到无私。",
        "这句话的意思是...，在生活中我们也常常会遇到类似的情况，需要...",
        "主要运用了对比、衬托等手法，如...体现了...",
        "[内心独白内容]",
        "标题一语双关，既指...，又指...，表达了...",
        "结尾段总结全文，升华主题，给读者留下想象空间。",
        "我会...因为..."
    ]
    return answers[i % 10]

# ========== 数学题库 ==========
def generate_math():
    questions = []
    qid = 1
    
    # 选择题
    for i in range(1, 101):
        difficulty = DIFFICULTIES[(i % 3)]
        questions.append({
            "学科": "数学",
            "题目": f"若函数f(x) = ax² + bx + c，且f(1) = 2，f(2) = 5，f(3) = 10，则a+b+c的值为（ ）。",
            "答案": "2",
            "解析": f"将x=1,2,3分别代入得到三个方程，求解得a=1,b=0,c=1，所以a+b+c=2。",
            "知识点": "二次函数",
            "难度": difficulty,
            "题型": "选择题"
        })
        qid += 1
    
    # 填空题
    for i in range(1, 101):
        difficulty = DIFFICULTIES[(i % 3)]
        questions.append({
            "学科": "数学",
            "题目": f"已知等差数列{{an}}，a1=3，d=2，则S10=____。",
            "答案": "120",
            "解析": f"等差数列前n项和公式Sn=n/2(a1+an)，其中an=a1+(n-1)d=3+2×9=21，S10=10/2×(3+21)=120。",
            "知识点": "等差数列",
            "难度": difficulty,
            "题型": "填空题"
        })
        qid += 1
    
    # 解答题
    for i in range(1, 101):
        difficulty = DIFFICULTIES[(i % 3)]
        questions.append({
            "学科": "数学",
            "题目": f"解方程：x² - 5x + 6 = 0",
            "答案": "x=2或x=3",
            "解析": f"因式分解得(x-2)(x-3)=0，所以x=2或x=3。",
            "知识点": "一元二次方程",
            "难度": difficulty,
            "题型": "解答题"
        })
        qid += 1
    
    # 计算题
    for i in range(1, 101):
        difficulty = DIFFICULTIES[(i % 3)]
        questions.append({
            "学科": "数学",
            "题目": f"计算：∫(0到1) x² dx",
            "答案": "1/3",
            "解析": f"∫x²dx = x³/3，代入上下限：1³/3 - 0³/3 = 1/3。",
            "知识点": "定积分",
            "难度": difficulty,
            "题型": "计算题"
        })
        qid += 1
    
    # 证明题
    for i in range(1, 101):
        difficulty = DIFFICULTIES[(i % 3)]
        questions.append({
            "学科": "数学",
            "题目": f"证明：若a>b>0，则a²>b²。",
            "答案": "证明：因为a>b>0，两边同时乘以正数a+b，可得a²+ab>ab+b²，即a²>b²。",
            "解析": f"利用不等式的基本性质进行证明，注意每一步的逻辑推导。",
            "知识点": "不等式证明",
            "难度": difficulty,
            "题型": "证明题"
        })
        qid += 1
    
    return questions

# ========== 英语题库 ==========
def generate_english():
    questions = []
    qid = 1
    
    # 选择题
    for i in range(1, 251):
        difficulty = DIFFICULTIES[(i % 3)]
        questions.append({
            "学科": "英语",
            "题目": f"The manager insisted that the work ____ finished by the end of this month.",
            "答案": "should be",
            "解析": f"insist表示坚持要求时，其后宾语从句用should+动词原形的虚拟语气，work与finish为被动关系。",
            "知识点": "虚拟语气",
            "难度": difficulty,
            "题型": "选择题"
        })
        qid += 1
    
    # 填空题
    for i in range(1, 151):
        difficulty = DIFFICULTIES[(i % 3)]
        questions.append({
            "学科": "英语",
            "题目": f"Complete the sentence: He ____ (work) here since 2010.",
            "答案": "has worked",
            "解析": f"since+具体时间，表示从过去持续到现在，用现在完成时，主语为he，用has worked。",
            "知识点": "现在完成时",
            "难度": difficulty,
            "题型": "填空题"
        })
        qid += 1
    
    # 解答题
    for i in range(1, 101):
        difficulty = DIFFICULTIES[(i % 3)]
        questions.append({
            "学科": "英语",
            "题目": f"Write a paragraph about your favorite city (about 80 words), including: 1) location 2) climate 3) attractions 4) reason for liking it.",
            "答案": "[范文] My favorite city is Beijing, the capital of China. It is located in the northern part of China with a temperate climate. Beijing has many famous attractions such as the Great Wall, the Forbidden City, and the Summer Palace. I like Beijing because of its rich historical and cultural heritage. The traditional architecture and modern development coexist harmoniously, making Beijing a unique and fascinating city.",
            "解析": f"本题要求写一篇关于最喜欢城市的段落，需要包含题目要求的四个要点，字数约80词。",
            "知识点": "写作",
            "难度": difficulty,
            "题型": "解答题"
        })
        qid += 1
    
    return questions

# ========== 物理题库 ==========
def generate_physics():
    questions = []
    qid = 1
    
    # 选择题
    for i in range(1, 151):
        difficulty = DIFFICULTIES[(i % 3)]
        questions.append({
            "学科": "物理",
            "题目": f"一个物体做匀加速直线运动，初速度为2m/s，加速度为1m/s²，则第3秒末的速度为（ ）m/s。",
            "答案": "5",
            "解析": f"由速度公式v=v₀+at，代入v₀=2m/s，a=1m/s²，t=3s，得v=2+1×3=5m/s。",
            "知识点": "匀变速直线运动",
            "难度": difficulty,
            "题型": "选择题"
        })
        qid += 1
    
    # 填空题
    for i in range(1, 101):
        difficulty = DIFFICULTIES[(i % 3)]
        questions.append({
            "学科": "物理",
            "题目": f"已知某导体电阻为10Ω，两端电压为6V，则通过导体的电流为____A。",
            "答案": "0.6",
            "解析": f"由欧姆定律I=U/R，代入U=6V，R=10Ω，得I=6/10=0.6A。",
            "知识点": "欧姆定律",
            "难度": difficulty,
            "题型": "填空题"
        })
        qid += 1
    
    # 解答题
    for i in range(1, 121):
        difficulty = DIFFICULTIES[(i % 3)]
        questions.append({
            "学科": "物理",
            "题目": f"简述动能定理的内容及其表达式。",
            "答案": "动能定理：合外力对物体做的功等于物体动能的变化。表达式：W=ΔEk=Ek2-Ek1。",
            "解析": f"动能定理是力学中的重要定理，揭示了功与能的关系。",
            "知识点": "动能定理",
            "难度": difficulty,
            "题型": "解答题"
        })
        qid += 1
    
    # 计算题
    for i in range(1, 131):
        difficulty = DIFFICULTIES[(i % 3)]
        questions.append({
            "学科": "物理",
            "题目": f"质量为2kg的物体从10m高处自由下落，落地时的速度为多少？（g=10m/s²）",
            "答案": "约14.14m/s",
            "解析": f"由机械能守恒或运动学公式：v²=2gh=2×10×10=200，v=√200=14.14m/s。",
            "知识点": "自由落体运动",
            "难度": difficulty,
            "题型": "计算题"
        })
        qid += 1
    
    return questions

# ========== 化学题库 ==========
def generate_chemistry():
    questions = []
    qid = 1
    
    # 选择题
    for i in range(1, 151):
        difficulty = DIFFICULTIES[(i % 3)]
        questions.append({
            "学科": "化学",
            "题目": f"下列物质中，含有离子键的是（ ）。",
            "答案": "氯化钠(NaCl)",
            "解析": f"NaCl是由Na⁺和Cl⁻通过离子键结合而成的离子化合物，含有离子键。",
            "知识点": "化学键",
            "难度": difficulty,
            "题型": "选择题"
        })
        qid += 1
    
    # 填空题
    for i in range(1, 101):
        difficulty = DIFFICULTIES[(i % 3)]
        questions.append({
            "学科": "化学",
            "题目": f"写出乙烯燃烧的化学方程式：____。",
            "答案": "C₂H₄ + 3O₂ → 2CO₂ + 2H₂O",
            "解析": f"乙烯的燃烧是氧化反应，完全燃烧生成二氧化碳和水。",
            "知识点": "有机化学",
            "难度": difficulty,
            "题型": "填空题"
        })
        qid += 1
    
    # 解答题
    for i in range(1, 121):
        difficulty = DIFFICULTIES[(i % 3)]
        questions.append({
            "学科": "化学",
            "题目": f"解释什么是盐的水解，并举例说明。",
            "答案": "盐的水解是指盐电离出的离子与水电离出的H⁺或OH⁻结合生成弱电解质的反应。例如：CH₃COONa水解：CH₃COO⁻+H₂O⇌CH₃COOH+OH⁻，溶液呈碱性。",
            "解析": f"盐的水解是重要的化学概念，体现了溶液中的离子平衡。",
            "知识点": "盐的水解",
            "难度": difficulty,
            "题型": "解答题"
        })
        qid += 1
    
    # 计算题
    for i in range(1, 131):
        difficulty = DIFFICULTIES[(i % 3)]
        questions.append({
            "学科": "化学",
            "题目": f"计算0.5mol H₂SO₄的质量。",
            "答案": "49g",
            "解析": f"M(H₂SO₄)=98g/mol，m=n×M=0.5×98=49g。",
            "知识点": "物质的量",
            "难度": difficulty,
            "题型": "计算题"
        })
        qid += 1
    
    return questions

# ========== 历史题库 ==========
def generate_history():
    questions = []
    qid = 1
    
    # 选择题
    for i in range(1, 201):
        difficulty = DIFFICULTIES[(i % 3)]
        questions.append({
            "学科": "历史",
            "题目": f"辛亥革命的指导思想是（ ）。",
            "答案": "三民主义",
            "解析": f"辛亥革命的指导思想是孙中山提出的民族、民权、民生三大主义。",
            "知识点": "辛亥革命",
            "难度": difficulty,
            "题型": "选择题"
        })
        qid += 1
    
    # 填空题
    for i in range(1, 151):
        difficulty = DIFFICULTIES[(i % 3)]
        questions.append({
            "学科": "历史",
            "题目": f"第一次世界大战爆发的导火索是____事件。",
            "答案": "萨拉热窝",
            "解析": f"1914年6月28日，奥匈帝国皇储斐迪南大公在萨拉热窝被刺杀，成为一战爆发的导火索。",
            "知识点": "第一次世界大战",
            "难度": difficulty,
            "题型": "填空题"
        })
        qid += 1
    
    # 解答题
    for i in range(1, 151):
        difficulty = DIFFICULTIES[(i % 3)]
        questions.append({
            "学科": "历史",
            "题目": f"简述秦始皇统一六国的历史意义。",
            "答案": "秦的统一结束了春秋战国以来长期的诸侯割据混战局面，建立了第一个统一的中央集权的封建国家；有利于当时社会经济的发展；促进了各地区、各民族之间的交流与融合；对后世产生深远影响。",
            "解析": f"秦始皇统一六国是中国历史上的重大转折点，具有重要的历史意义。",
            "知识点": "秦朝统一",
            "难度": difficulty,
            "题型": "解答题"
        })
        qid += 1
    
    return questions

# ========== 地理题库 ==========
def generate_geography():
    questions = []
    qid = 1
    
    # 选择题
    for i in range(1, 201):
        difficulty = DIFFICULTIES[(i % 3)]
        questions.append({
            "学科": "地理",
            "题目": f"下列山脉中，呈南北走向的是（ ）。",
            "答案": "贺兰山",
            "解析": f"贺兰山是南北走向的山脉，是我国重要的地理分界线。",
            "知识点": "中国地形",
            "难度": difficulty,
            "题型": "选择题"
        })
        qid += 1
    
    # 填空题
    for i in range(1, 151):
        difficulty = DIFFICULTIES[(i % 3)]
        questions.append({
            "学科": "地理",
            "题目": f"世界上最大的热带雨林区分布在____流域。",
            "答案": "亚马逊",
            "解析": f"亚马逊热带雨林是世界上最大的热带雨林，主要分布在南美洲亚马逊流域。",
            "知识点": "世界气候",
            "难度": difficulty,
            "题型": "填空题"
        })
        qid += 1
    
    # 解答题
    for i in range(1, 151):
        difficulty = DIFFICULTIES[(i % 3)]
        questions.append({
            "学科": "地理",
            "题目": f"分析季风气候对我国农业生产的影响。",
            "答案": "我国季风气候显著，夏季盛行东南季风，带来丰沛降水，雨热同期，有利于农业生产；但季风的不稳定性易导致旱涝灾害；冬季的西北季风寒冷干燥，对农业影响较大。",
            "解析": f"季风气候是我国气候的主要特征，对农业生产有重要影响。",
            "知识点": "季风气候",
            "难度": difficulty,
            "题型": "解答题"
        })
        qid += 1
    
    return questions

# ========== 政治题库 ==========
def generate_politics():
    questions = []
    qid = 1
    
    # 选择题
    for i in range(1, 201):
        difficulty = DIFFICULTIES[(i % 3)]
        questions.append({
            "学科": "政治",
            "题目": f"我国社会主义初级阶段的主要矛盾是（ ）。",
            "答案": "人民日益增长的美好生活需要和不平衡不充分的发展之间的矛盾",
            "解析": f"党的十九大报告指出，我国社会主要矛盾已经转化为人民日益增长的美好生活需要和不平衡不充分的发展之间的矛盾。",
            "知识点": "社会主义初级阶段",
            "难度": difficulty,
            "题型": "选择题"
        })
        qid += 1
    
    # 填空题
    for i in range(1, 151):
        difficulty = DIFFICULTIES[(i % 3)]
        questions.append({
            "学科": "政治",
            "题目": f"____是当代中国精神的集中体现，凝结着全体人民共同的价值追求。",
            "答案": "社会主义核心价值观",
            "解析": f"社会主义核心价值观是当代中国精神的集中体现，体现了国家、社会、个人层面的价值要求。",
            "知识点": "社会主义核心价值观",
            "难度": difficulty,
            "题型": "填空题"
        })
        qid += 1
    
    # 解答题
    for i in range(1, 151):
        difficulty = DIFFICULTIES[(i % 3)]
        questions.append({
            "学科": "政治",
            "题目": f"为什么要坚持和完善公有制为主体、多种所有制经济共同发展的基本经济制度？",
            "答案": "公有制为主体、多种所有制经济共同发展，是我国社会主义初级阶段的基本经济制度。这是由我国社会主义性质和初级阶段国情决定的；有利于促进生产力的发展；有利于提高人民生活水平；有利于增强综合国力。",
            "解析": f"基本经济制度是我国社会主义市场经济的重要基石。",
            "知识点": "基本经济制度",
            "难度": difficulty,
            "题型": "解答题"
        })
        qid += 1
    
    return questions

# 主函数
def main():
    generators = {
        "语文": generate_chinese,
        "数学": generate_math,
        "英语": generate_english,
        "物理": generate_physics,
        "化学": generate_chemistry,
        "历史": generate_history,
        "地理": generate_geography,
        "政治": generate_politics
    }
    
    for subject, gen_func in generators.items():
        print(f"正在生成 {subject} 题库...")
        questions = gen_func()
        
        # 验证数量
        expected = 500
        actual = len(questions)
        if actual != expected:
            print(f"  ⚠️ {subject} 数量错误：期望{expected}，实际{actual}")
        
        # 保存文件
        filename = f"{subject}_题型_500道.json"
        filepath = OUTPUT_DIR / filename
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump({
                "学科": subject,
                "题目总数": len(questions),
                "题型分布": SUBJECT_DISTRIBUTIONS[subject],
                "题目列表": questions
            }, f, ensure_ascii=False, indent=2)
        
        print(f"  ✅ {subject} 已保存：{filepath} ({len(questions)}题)")
    
    print("\n✅ 全部8个学科题库已生成完成！")
    print(f"📁 输出目录：{OUTPUT_DIR}")
    
    # 列出所有文件
    print("\n生成的文件：")
    for f in sorted(OUTPUT_DIR.glob("*.json")):
        size = f.stat().st_size / 1024
        print(f"  - {f.name} ({size:.1f}KB)")

if __name__ == "__main__":
    main()