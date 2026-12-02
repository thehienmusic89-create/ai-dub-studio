
import gradio as gr
import os

def check_video(video, voice, permission):
    if not video:
        return "⚠️ Bạn chưa tải video gốc."

    if not voice:
        return "⚠️ Bạn chưa tải video mẫu giọng nói."

    if not permission:
        return "⚠️ Bạn chưa xác nhận quyền sử dụng giọng nói."

    return (
        "✅ Đã nhận video gốc.\n"
        "✅ Đã nhận video mẫu giọng nói.\n"
        "✅ Đã xác nhận quyền sử dụng.\n\n"
        "Hệ thống đã nhận đủ dữ liệu đầu vào.\n"
        "Các module AI sẽ được kết nối ở những bước tiếp theo."
    )

with gr.Blocks(title="AI Dub Studio Backend") as app:

    gr.Markdown("# 🎙️ AI DUB STUDIO")
    gr.Markdown("Backend xử lý video và lồng tiếng AI")

    video = gr.Video(
        label="Video gốc cần Việt hóa"
    )

    voice = gr.Video(
        label="Video mẫu giọng nói"
    )

    permission = gr.Checkbox(
        label="Tôi có quyền sử dụng giọng nói mẫu"
    )

    button = gr.Button(
        "KIỂM TRA DỮ LIỆU",
        variant="primary"
    )

    result = gr.Textbox(
        label="Trạng thái hệ thống",
        lines=7
    )

    button.click(
        fn=check_video,
        inputs=[video, voice, permission],
        outputs=result
    )

if __name__ == "__main__":
    app.launch()
 
