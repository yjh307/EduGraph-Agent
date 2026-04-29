import gradio as gr
from agent_core import run_multi_agent_workflow

def process_input(question, wrong_answer):
    # 使用生成器实现流式输出效果，展示 Agent 工作流的动态过程
    output_text = ""
    for step_result in run_multi_agent_workflow(question, wrong_answer):
        output_text += step_result
        yield output_text

# 构建高逼格的 Web UI
with gr.Blocks(title="EduGraph-Agent 诊断系统", theme=gr.themes.Soft()) as demo:
    gr.Markdown("# 🧠 EduGraph-Agent: 个性化考研/专业课错题诊断导师")
    gr.Markdown("模拟多 Agent 协同工作流：知识拆解 -> 逻辑诊断 -> 微课生成 -> 沙盒变式闭环")

    with gr.Row():
        with gr.Column(scale=1):
            ques_input = gr.Textbox(
                label="录入题目 (例如: C语言指针选择题 或 考研长难句语法)",
                lines=5,
                placeholder="在此输入题干..."
            )
            ans_input = gr.Textbox(
                label="学生的错误答案",
                lines=2,
                placeholder="在此输入错答..."
            )
            submit_btn = gr.Button("🚀 启动 Multi-Agent 诊断工作流", variant="primary")

        with gr.Column(scale=1.5):
            output_display = gr.Textbox(label="Agent 协同推理与诊断日志", lines=20)

    submit_btn.click(
        fn=process_input,
        inputs=[ques_input, ans_input],
        outputs=output_display
    )

if __name__ == "__main__":
    print("Starting EduGraph-Agent Web Server...")
    demo.queue().launch()
