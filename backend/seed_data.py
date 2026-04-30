#!/usr/bin/env python3
"""
伴学网种子数据
用于初始化/重建数据库测试数据
用法：python seed_data.py
"""
import uuid, sys
sys.path.insert(0, ".")

from app.database import sync_engine
from app.models.chapter import Chapter
from app.models.question import Question, QuestionOption, QuestionType
from app.models.user import User, UserRole
from passlib.context import CryptContext
from sqlmodel import Session

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def seed():
    with Session(sync_engine) as session:
        # 1. 测试用户
        users = [
            User(
                id="seed-user-001",
                phone="13800138000",
                password_hash=pwd_context.hash("test123456"),
                role=UserRole.STUDENT,
                nickname="测试用户A",
            ),
            User(
                id="seed-user-002",
                phone="13900001111",
                password_hash=pwd_context.hash("test123456"),
                role=UserRole.STUDENT,
                nickname="测试用户B",
            ),
        ]
        for u in users:
            session.add(u)

        # 2. 章节
        chapters = [
            Chapter(id="seed-ch-001", name="一元二次方程", subject="数学", grade=9, order_index=1, exam_weight="20%"),
            Chapter(id="seed-ch-002", name="二次函数", subject="数学", grade=9, order_index=2, exam_weight="25%"),
            Chapter(id="seed-ch-003", name="相似三角形", subject="数学", grade=9, order_index=3, exam_weight="15%"),
            Chapter(id="seed-ch-004", name="力的合成与分解", subject="物理", grade=9, order_index=1, exam_weight="20%"),
        ]
        for c in chapters:
            session.add(c)

        # 3. 题目 - 一元二次方程章节（seed-ch-001）
        questions = [
            Question(
                id="seed-q-001",
                content="已知关于x的方程 x² - 5x + c = 0 有两个不相等的实数根，则c的取值范围是____",
                answer="c < 25/4",
                analysis="利用判别式 Δ = 25 - 4c > 0，得 c < 25/4",
                difficulty=2,
                question_type=QuestionType.CHOICE,
                source="2023年北京市中考数学真题",
                source_year=2023,
                score=5,
                chapter_id="seed-ch-001",
            ),
            Question(
                id="seed-q-002",
                content="若一元二次方程 ax² + bx + c = 0 (a≠0) 的判别式为0，则方程____",
                answer="有两个相等的实数根",
                analysis="判别式 Δ = b² - 4ac = 0 时，方程有两个相等的实数根",
                difficulty=1,
                question_type=QuestionType.FILL,
                source="2022年上海市中考数学模拟",
                source_year=2022,
                score=5,
                chapter_id="seed-ch-001",
            ),
            Question(
                id="seed-q-003",
                content="方程 x² - 4x + 4 = 0 的解为____",
                answer="x = 2",
                analysis="因式分解：(x-2)² = 0，解得 x = 2",
                difficulty=1,
                question_type=QuestionType.FILL,
                source="2022年上海市中考数学模拟",
                source_year=2022,
                score=5,
                chapter_id="seed-ch-001",
            ),
            Question(
                id="seed-q-004",
                content="已知方程 x² + mx + 9 = 0 有两个相等的实数根，则 m = ____",
                answer="m = 6 或 m = -6",
                analysis="判别式 Δ = m² - 36 = 0，得 m² = 36，所以 m = ±6",
                difficulty=2,
                question_type=QuestionType.FILL,
                source="2023年广东省中考数学真题",
                source_year=2023,
                score=5,
                chapter_id="seed-ch-001",
            ),
            Question(
                id="seed-q-005",
                content="用配方法解方程 x² - 6x + 5 = 0，变形正确的是____",
                answer="(x-3)² = 4",
                analysis="x² - 6x + 9 = -5 + 9，即 (x-3)² = 4",
                difficulty=2,
                question_type=QuestionType.CHOICE,
                source="2022年江苏省中考数学真题",
                source_year=2022,
                score=5,
                chapter_id="seed-ch-001",
            ),
            Question(
                id="seed-q-006",
                content="若方程 x² - 3x + k = 0 无实数根，则 k 的取值范围是____",
                answer="k > 9/4",
                analysis="判别式 Δ = 9 - 4k < 0，得 k > 9/4",
                difficulty=2,
                question_type=QuestionType.FILL,
                source="2023年浙江省中考数学真题",
                source_year=2023,
                score=5,
                chapter_id="seed-ch-001",
            ),
            Question(
                id="seed-q-007",
                content="一元二次方程 x² - 2x - 3 = 0 的两根分别为 x₁ 和 x₂，则 x₁ + x₂ = ____，x₁ · x₂ = ____",
                answer="2, -3",
                analysis="根据韦达定理：x₁ + x₂ = 2，x₁ · x₂ = -3",
                difficulty=2,
                question_type=QuestionType.FILL,
                source="2022年中考数学模拟",
                source_year=2022,
                score=5,
                chapter_id="seed-ch-001",
            ),
            Question(
                id="seed-q-008",
                content="已知关于 x 的方程 x² - (k+1)x + k = 0 的一个根是 2，则 k = ____",
                answer="k = 2",
                analysis="将 x = 2 代入：(2)² - (k+1)(2) + k = 0，解得 k = 2",
                difficulty=2,
                question_type=QuestionType.FILL,
                source="2023年山东省中考数学真题",
                source_year=2023,
                score=5,
                chapter_id="seed-ch-001",
            ),
            Question(
                id="seed-q-009",
                content="方程 x² = 4 的解为____",
                answer="x = 2 或 x = -2",
                analysis="直接开平方：x = ±2",
                difficulty=1,
                question_type=QuestionType.FILL,
                source="2022年基础练习",
                source_year=2022,
                score=5,
                chapter_id="seed-ch-001",
            ),
            Question(
                id="seed-q-010",
                content="若关于 x 的一元二次方程 (m-1)x² + 2x + 1 = 0 有两个实数根，则 m 的取值范围是____",
                answer="m < 2 且 m ≠ 1",
                analysis="判别式 Δ = 4 - 4(m-1) = 8 - 4m > 0，得 m < 2，且二次项系数 m-1 ≠ 0",
                difficulty=3,
                question_type=QuestionType.FILL,
                source="2023年四川省中考数学真题",
                source_year=2023,
                score=5,
                chapter_id="seed-ch-001",
            ),
            # 二次函数章节（seed-ch-002）
            Question(
                id="seed-q-011",
                content="抛物线 y = x² - 4x + 3 的顶点坐标是____",
                answer="(2, -1)",
                analysis="利用顶点公式 x = -b/2a = 2，代入得 y = -1",
                difficulty=1,
                question_type=QuestionType.FILL,
                source="2022年上海市中考数学模拟",
                source_year=2022,
                score=5,
                chapter_id="seed-ch-002",
            ),
        ]
        for q in questions:
            session.add(q)

        # 4. 选择题选项
        options = [
            # seed-q-001 选项
            QuestionOption(id=str(uuid.uuid4()), question_id="seed-q-001", option_label="A", option_content="c > 25/4"),
            QuestionOption(id=str(uuid.uuid4()), question_id="seed-q-001", option_label="B", option_content="c < 25/4"),
            QuestionOption(id=str(uuid.uuid4()), question_id="seed-q-001", option_label="C", option_content="c ≤ 25/4"),
            QuestionOption(id=str(uuid.uuid4()), question_id="seed-q-001", option_label="D", option_content="c ≥ 25/4"),
            # seed-q-005 选项
            QuestionOption(id=str(uuid.uuid4()), question_id="seed-q-005", option_label="A", option_content="(x-3)² = 4"),
            QuestionOption(id=str(uuid.uuid4()), question_id="seed-q-005", option_label="B", option_content="(x-3)² = -4"),
            QuestionOption(id=str(uuid.uuid4()), question_id="seed-q-005", option_label="C", option_content="(x-3)² = 5"),
            QuestionOption(id=str(uuid.uuid4()), question_id="seed-q-005", option_label="D", option_content="(x-3)² = 9"),
        ]
        for o in options:
            session.add(o)

        session.commit()
        print("Seed data inserted:")
        print(f"  Users: {len(users)}")
        print(f"  Chapters: {len(chapters)}")
        print(f"  Questions: {len(questions)}")
        print(f"  Options: {len(options)}")


if __name__ == "__main__":
    seed()
