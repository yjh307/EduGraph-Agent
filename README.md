# EduGraph-Agent: Personalized Diagnostic Tutor 🧠

基于大模型多智能体协同（Multi-Agent Collaboration）与长链推理（Chain-of-Thought）构建的个性化考研/深度学习辅导引擎。

## 🎯 核心痛点解决
传统的题海战术效率低下，学生难以准确定位自身在复杂知识点（如 C 语言指针逻辑、考研英语长难句语法）上的根本认知盲区。本项目通过动态追踪和诊断，将错题转化为个性化的知识图谱节点修复方案。

## ⚙️ 核心逻辑流 (Core Workflow)
1. **题意拆解 (Parsing Agent)**: 通过 CoT 拆解题目核心考点。
2. **断点诊断 (Diagnostic Agent)**: 对比标准答案与用户错答，逆推用户的思维断点。
3. **定制微课 (Tutor Agent)**: 基于认知盲区生成定制化讲解。
4. **闭环验证 (Generator Agent & Sandbox)**: 动态生成 3 道难度递进的变式题，并调用代码沙盒（Code Sandbox）进行运行验证。

## 🚀 架构图
```mermaid
graph TD
    A[用户输入错题 & 错误答案] --> B(Parsing Agent: 考点拆解)
    B --> C{Diagnostic Agent: 认知盲区推理}
    C --> D[Tutor Agent: 生成定制微课]
    C --> E[Generator Agent: 动态变式题生成]
    E --> F((代码沙盒 / 词库工具))
    D --> G[闭环反馈给用户]
    F --> G
```

🛠️ 快速启动

1.  pip install -r requirements.txt
2.  复制 .env.example 为 .env 并填入您的 API Key。
3.  运行 python main.py 启动 Web 交互界面。

