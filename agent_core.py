import os
from openai import OpenAI
from dotenv import load_dotenv
from tools_sandbox import run_c_code_sandbox

load_dotenv()

client = OpenAI(
    api_key=os.getenv("API_KEY", "sk-xxx"),
    base_url=os.getenv("BASE_URL", "https://api.openai.com/v1")
)
MODEL = os.getenv("MODEL_NAME", "gpt-3.5-turbo")

def diagnostic_agent(question: str, wrong_answer: str) -> str:
    """
    Agent 1: 负责进行长链推理，分析思维断点
    """
    prompt = f"""
    你是一个考研/深度学习诊断专家。请使用 Chain-of-Thought (思维链) 方式分析。
    【题目】：{question}
    【学生的错误答案】：{wrong_answer}

    请按以下步骤输出：
    1. 核心考点拆解（列出本题考察的 2-3 个知识节点）
    2. 学生的思维断点推理（不要只说他错了，要推理他“为什么”会得出这个错误答案，是语法薄弱还是逻辑溢出？）
    """
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "system", "content": prompt}],
        temperature=0.3
    )
    return response.choices[0].message.content

def tutor_agent(diagnosis: str) -> str:
    """
    Agent 2: 负责根据诊断结果生成微课讲解
    """
    prompt = f"""
    基于以下针对学生的【诊断报告】，生成一段 200 字左右的“定制化微课讲解”。
    语气要像一个循循善诱的导师，直击痛点，避免废话。
    【诊断报告】：\n{diagnosis}
    """
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "system", "content": prompt}],
        temperature=0.7
    )
    return response.choices[0].message.content

def generator_agent(question: str, diagnosis: str) -> tuple:
    """
    Agent 3: 负责动态生成变式题并调用沙盒
    """
    prompt = f"""
    基于原始【题目】和【诊断报告】，动态生成 3 道难度递进的同类变式题。
    如果是 C 语言题目，请附带一段测试代码用于沙盒验证。
    【题目】：{question}\n【诊断报告】：{diagnosis}
    """
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "system", "content": prompt}],
        temperature=0.5
    )

    generation_result = response.choices[0].message.content

    # 模拟工具调用：将生成的代码送入沙盒验证闭环
    sandbox_log = run_c_code_sandbox(generation_result)

    return generation_result, sandbox_log

def run_multi_agent_workflow(question: str, wrong_answer: str):
    """协调多个 Agent 完成闭环工作流"""
    yield "🔄 [Agent 1] 正在启动 CoT 推理，拆解考点并诊断思维断点...\n"
    diagnosis = diagnostic_agent(question, wrong_answer)
    yield f"🧠 【诊断结果】:\n{diagnosis}\n\n"
    yield "🔄 [Agent 2] 正在根据认知盲区，生成定制化微课...\n"
    lesson = tutor_agent(diagnosis)
    yield f"👨‍🏫 【专属微课】:\n{lesson}\n\n"
    yield "🔄 [Agent 3] 正在调用知识图谱，动态生成变式题并执行沙盒验证...\n"
    variants, sandbox_log = generator_agent(question, diagnosis)
    yield f"📝 【进阶变式题】:\n{variants}\n\n"
    yield f"🛠️ 【沙盒验证日志】: {sandbox_log}\n\n"
    yield "✅ 闭环学习辅导完成！"

"""