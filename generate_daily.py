import os
import json
import datetime
import urllib.request

DEEPSEEK_API_KEY = os.environ["DEEPSEEK_API_KEY"]
GIST_TOKEN = os.environ["GIST_TOKEN"]
GIST_ID = os.environ["GIST_ID"]
GIST_FILENAME = "study.json"
NUM_QUESTIONS = 5  # 每科每天生成的题数，可按需改成 10

beijing_tz = datetime.timezone(datetime.timedelta(hours=8))
now = datetime.datetime.now(beijing_tz)
today_str = now.strftime("%Y-%m-%d")
day_index = now.timetuple().tm_yday

# 按天数自动轮换考点，避免每天出重复的题
SUBJECTS = {
    "408": {
        "name": "408 专业课",
        "topics": [
            "操作系统 · 虚拟分页与页面置换算法",
            "计算机组成原理 · Cache 地址映射与替换策略",
            "计算机网络 · TCP 拥塞控制与可靠传输",
            "数据结构 · 二叉树遍历与线索二叉树",
            "操作系统 · 进程同步、信号量与死锁",
            "计算机组成原理 · 指令流水线与数据冒险",
            "计算机网络 · IP 子网划分与路由聚合",
            "数据结构 · 图的最短路径与最小生成树"
        ]
    },
    "math": {
        "name": "考研数学",
        "topics": [
            "高数 · 极限计算与等价无穷小替换",
            "高数 · 中值定理与导数应用",
            "高数 · 不定积分与定积分计算技巧",
            "高数 · 多元函数微分与极值",
            "线代 · 矩阵的秩与线性方程组解的结构",
            "线代 · 特征值、特征向量与相似对角化"
        ]
    },
    "en": {
        "name": "考研英语一",
        "topics": [
            "考研英语一 · 长难句语法结构与指代识别",
            "考研英语一 · 核心熟词僻义与语境词义辨析",
            "考研英语一 · 阅读理解细节题与干扰项排除",
            "考研英语一 · 完形填空逻辑衔接词辨析"
        ]
    },
    "sd": {
        "name": "Stable Diffusion",
        "topics": [
            "Stable Diffusion · 采样器(Sampler)与步数/CFG参数调优",
            "Stable Diffusion · ControlNet 核心预处理器与权重控制",
            "Stable Diffusion · LoRA 模型触发词、权重与融合技巧",
            "Stable Diffusion · 图生图重绘幅度与高清修复(Hires.fix)"
        ]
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

def generate_quiz(subject_name, topic):
    url = "https://api.deepseek.com/chat/completions"
    headers = {
        "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
        "Content-Type": "application/json"
    }
    prompt = f"""请围绕【{subject_name} - {topic}】出 {NUM_QUESTIONS} 道高质量单选题（考研/实战难度，有明确区分度和防坑点）。
必须严格返回合法的 JSON 对象，格式如下：
{{
  "questions": [
    {{
      "question": "题干内容",
      "options": ["A. 选项内容", "B. 选项内容", "C. 选项内容", "D. 选项内容"],
      "answer": "A",
      "explanation": "详细解析：先说明正确选项的推导过程，再简要指出常见错误选项的坑点。"
    }}
  ]
}}
注意：answer 只能是 "A"、"B"、"C"、"D" 四个大写字母之一。"""

    payload = {
        "model": "deepseek-chat",
        "response_format": {"type": "json_object"},
        "messages": [
            {"role": "system", "content": "你是一位严谨的考研408、数学、英语及AI技术出题专家，只输出标准 JSON。"},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.7
    }
    req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=90) as resp:
        res = json.loads(resp.read().decode("utf-8"))
        content = res["choices"][0]["message"]["content"]
        return json.loads(content)["questions"]

def main():
    quizzes = {}
    for key, info in SUBJECTS.items():
        topic = info["topics"][day_index % len(info["topics"])]
        print(f"正在生成 [{info['name']}] {topic} ...")
        try:
            qs = generate_quiz(info["name"], topic)
            quizzes[key] = {
                "title": info["name"],
                "topic": topic,
                "questions": qs
            }
        except Exception as e:
            print(f"[{key}] 生成失败: {e}")

    final_data = {
        "date": today_str,
        "quizzes": quizzes
    }

    gist_url = f"https://api.github.com/gists/{GIST_ID}"
    github_request(gist_url, method="PATCH", payload={
        "files": {
            GIST_FILENAME: {
                "content": json.dumps(final_data, ensure_ascii=False, indent=2)
            }
        }
    })
    print(f"今日测验 ({today_str}) 已全部生成并写入 {GIST_FILENAME}！")

if __name__ == "__main__":
    main()
