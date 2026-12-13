import os
import json
import datetime
import urllib.request

DEEPSEEK_API_KEY = os.environ["DEEPSEEK_API_KEY"]
GIST_TOKEN = os.environ["GIST_TOKEN"]
GIST_ID = os.environ["GIST_ID"]
GIST_FILENAME = "study.json"
NUM_QUESTIONS = 5

beijing_tz = datetime.timezone(datetime.timedelta(hours=8))
today_str = datetime.datetime.now(beijing_tz).strftime("%Y-%m-%d")

# 默认零基础考点配置（如果你在网页端改了考点，会自动优先用你的设置）
DEFAULT_CONFIG = {
    "level": "零基础入门",
    "subjects": {
        "408": {"title": "408 专业课", "topic": "计算机组成原理 · 进制转换与原码/反码/补码基础"},
        "math": {"title": "考研数学", "topic": "高数基础 · 函数极限的概念与简单等价无穷小"},
        "en": {"title": "考研英语一", "topic": "英语一基础 · 核心高频词与简单长难句主干提取"},
        "sd": {"title": "Stable Diffusion", "topic": "SD 入门 · 文生图核心参数(提示词/步数/CFG)的作用"}
    }
}

def github_request(url, method="GET", payload=None):
    headers = {
        "Authorization": f"Bearer {GIST_TOKEN}",
        "Accept": "application/vnd.github+json",
        "Content-Type": "application/json",
        "User-Agent": "Study-Quiz-Bot"
    }
    data = json.dumps(payload).encode("utf-8") if payload else None
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read().decode("utf-8"))

def generate_lesson_and_quiz(subject_name, topic, level):
    url = "https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
        "Content-Type": "application/json"
    }
    prompt = f"""你是一位擅长把复杂概念讲得通俗易懂的导师。请围绕【{subject_name} - {topic}】，按【{level}】难度生成今日微课小抄与 {NUM_QUESTIONS} 道配套单选题。

要求：
1. 如果是“零基础入门”，务必用大白话和生活类比讲清楚核心概念，题目直接对应小抄里的知识点，确保看完小抄就能做出来，建立信心。
2. 必须严格返回合法的 JSON 对象，格式如下：
{{
  "cheatsheet": "今日概念速通小抄（200~300字，用分段和要点写清楚核心原理、关键公式或避坑口诀，不要用复杂 Markdown 表格）",
  "questions": [
    {{
      "question": "题干内容",
      "options": ["A. 选项内容", "B. 选项内容", "C. 选项内容", "D. 选项内容"],
      "answer": "A",
      "explanation": "清晰易懂的解析：说明为什么选它，以及容易混淆的点。"
    }}
  ]
}}
注意：answer 只能是 "A"、"B"、"C"、"D" 四个大写字母之一。"""

    payload = {
        "model": "qwen-plus",
        "response_format": {"type": "json_object"},
        "messages": [
            {"role": "system", "content": "你是一位严谨且通俗易懂的考研与技术学习导师，只输出标准 JSON。"},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.7
    }
    req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=90) as resp:
        res = json.loads(resp.read().decode("utf-8"))
        return json.loads(res["choices"][0]["message"]["content"])

def main():
    gist_url = f"https://api.github.com/gists/{GIST_ID}"
    existing_data = {}
    try:
        gist = github_request(gist_url)
        raw = gist["files"].get(GIST_FILENAME, {}).get("content", "{}")
        existing_data = json.loads(raw)
    except Exception as e:
        print(f"读取旧配置失败，将使用默认配置: {e}")

    # 优先读取你在网页端自定义的考点和难度
    config = existing_data.get("config") or DEFAULT_CONFIG
    level = config.get("level", "零基础入门")
    subjects_cfg = config.get("subjects") or DEFAULT_CONFIG["subjects"]

    quizzes = {}
    for key, info in subjects_cfg.items():
        title = info.get("title", key)
        topic = info.get("topic", "").strip()
        if not topic:
            continue
        print(f"正在生成 [{title}] ({level}) - {topic} ...")
        try:
            res = generate_lesson_and_quiz(title, topic, level)
            quizzes[key] = {
                "title": title,
                "topic": topic,
                "level": level,
                "cheatsheet": res.get("cheatsheet", ""),
                "questions": res.get("questions", [])
            }
        except Exception as e:
            print(f"[{key}] 生成失败: {e}")

    final_data = {
        "date": today_str,
        "config": config,
        "quizzes": quizzes
    }

    github_request(gist_url, method="PATCH", payload={
        "files": {
            GIST_FILENAME: {
                "content": json.dumps(final_data, ensure_ascii=False, indent=2)
            }
        }
    })
    print(f"今日测验 ({today_str}) 已按你的自选配置生成并同步至 {GIST_FILENAME}！")

if __name__ == "__main__":
    main()
