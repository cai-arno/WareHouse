"""
批量导入4000道题库到伴学网
"""
import sys
import os
import json
import uuid

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sqlmodel import Session, text
from app.database import sync_engine

TOPICS_DIR = os.environ.get("TIB_TOPICS_DIR", "/app/tib-topics")

SUBJECT_MAP = {
    "语文": "chinese",
    "数学": "math",
    "英语": "english",
    "物理": "physics",
    "化学": "chemistry",
    "历史": "history",
    "地理": "geography",
    "政治": "politics",
}

DIFFICULTY_MAP = {
    "基础": 1,
    "中等": 2,
    "困难": 3,
}

QUESTION_TYPE_MAP = {
    "选择题": "single_choice",
    "填空题": "fill_blank",
    "解答题": "fill_blank",
}


def load_json_files():
    """加载所有JSON文件"""
    files = [
        "语文_题型_500道.json",
        "数学_题型_500道.json",
        "英语_题型_500道.json",
        "物理_题型_500道.json",
        "化学_题型_500道.json",
        "历史_题型_500道.json",
        "地理_题型_500道.json",
        "政治_题型_500道.json",
    ]
    all_questions = []
    for f in files:
        path = os.path.join(TOPICS_DIR, f)
        with open(path, "r", encoding="utf-8") as fp:
            data = json.load(fp)
            subject = data["学科"]
            for q in data["题目列表"]:
                q["_subject"] = subject
                all_questions.append(q)
    return all_questions


def ensure_chapter(session, subject_name):
    """确保章节存在，没有则创建"""
    subject_code = SUBJECT_MAP.get(subject_name, subject_name)
    chapter_id = f"tib-ch-{subject_code}"

    existing = session.execute(
        text("SELECT id FROM chapters WHERE id = :id"),
        {"id": chapter_id}
    ).first()

    if not existing:
        session.execute(
            text("INSERT INTO chapters (id, name, subject, grade, order_index) VALUES (:id, :name, :subject, :grade, :order_index)"),
            {"id": chapter_id, "name": f"{subject_name}题库", "subject": subject_name, "grade": 7, "order_index": 0}
        )
        session.commit()
    return chapter_id


def import_question(session, q, chapter_id):
    """导入单道题目"""
    qid = f"tib-{uuid.uuid4().hex[:12]}"

    difficulty = DIFFICULTY_MAP.get(q.get("难度", "中等"), 2)
    qtype = QUESTION_TYPE_MAP.get(q.get("题型", "选择题"), "single_choice")
    content = q.get("题目", "")
    answer = q.get("答案", "")
    analysis = q.get("解析", "")

    session.execute(
        text("""INSERT INTO questions
            (id, chapter_id, content, answer, analysis, difficulty, question_type, source, source_year, source_type, score)
            VALUES (:id, :chapter_id, :content, :answer, :analysis, :difficulty, :question_type, :source, :source_year, :source_type, :score)
        """),
        {
            "id": qid,
            "chapter_id": chapter_id,
            "content": content,
            "answer": answer,
            "analysis": analysis,
            "difficulty": difficulty,
            "question_type": qtype,
            "source": "tib-topics",
            "source_year": 2024,
            "source_type": "题库",
            "score": 5,
        }
    )
    return qid


def seed_all():
    questions = load_json_files()
    print(f"共加载 {len(questions)} 道题目")

    with Session(sync_engine) as session:
        total = 0
        by_subject = {}

        for q in questions:
            subject = q["_subject"]
            if subject not in by_subject:
                by_subject[subject] = 0

            chapter_id = ensure_chapter(session, subject)
            import_question(session, q, chapter_id)
            by_subject[subject] += 1
            total += 1

            if total % 500 == 0:
                session.commit()
                print(f"  已导入 {total} 题")

        session.commit()

        result = session.execute(text("SELECT COUNT(*) FROM questions"), {})
        print(f"\n当前数据库题目总数: {result.scalar()}")
        print("\n各学科导入数量:")
        for subj, cnt in by_subject.items():
            print(f"  {subj}: {cnt}")


if __name__ == "__main__":
    seed_all()
