from dotenv import load_dotenv
import gradio as gr
from pathlib import Path
from summarizer import Summarizer

load_dotenv(override=True)
CSS_PATH = Path(__file__).resolve().parent / "style.css"


summarizer = Summarizer(min_words=50)



with gr.Blocks(title="AI-Powered Web Page Summarizer") as demo:
    with gr.Column(elem_id="intro"):
        gr.Markdown("# AI-Powered Web Page Summarizer")
        gr.Markdown("Summarize web pages in your preferred language.")

    with gr.Column(elem_id="source-card"):
        url = gr.Textbox(
            label="Website URL",
            placeholder="https://example.com/article",
            elem_id="website",
        )

        with gr.Row(elem_id="settings-row"):
            providers = gr.Dropdown(
                choices=["Ollama", "OpenAI", "Gemini"],
                value="Ollama",
                label="Providers",
                elem_id="provider",
            )

            model = gr.Textbox(
                label="Model",
                placeholder="llama3.2:latest",
                elem_id="model",
            )

            language = gr.Dropdown(
                choices=["Persian", "English"],
                value="Persian",
                label="Summary Language",
                elem_id="language",
            )

            length = gr.Dropdown(
                choices=["Short", "Medium", "Long"],
                value="Short",
                label="Summary Length",
                elem_id="length",
            )

        button = gr.Button("Generate Summary", variant="primary", elem_id="generate")

    # Keep the model's response as plain text. Each paragraph has its own base
    # direction, even when a Persian sentence starts with a Latin product name.
    summary = gr.HTML(
        value="",
        label="Generated Summary",
        elem_id="summary",
        apply_default_css=False,
        html_template="""
            <div id="summary-label">Generated Summary</div>
            <div id="summary-text" role="textbox" aria-readonly="true"
                 aria-multiline="true" aria-labelledby="summary-label"
                 aria-live="polite" tabindex="0"></div>
        """,
        js_on_load=r"""
            function renderLine(line) {
                const row = document.createElement("div");
                const words = line.replace(/https?:\/\/\S+/gi, " ")
                                  .match(/[\p{L}\p{M}\u200c]+/gu) || [];
                const fa = words.filter(w => /\p{Script=Arabic}/u.test(w)).length;
                const en = words.filter(w => /\p{Script=Latin}/u.test(w)).length;
                row.dir = fa === en ? "auto" : fa > en ? "rtl" : "ltr";
                if (fa !== en) row.lang = fa > en ? "fa" : "en";

                // Isolate URLs and percentages so their punctuation stays in order.
                const inline = /(https?:\/\/[^\s<>"،؛؟]+|\p{N}+(?:[.,٫]\p{N}+)*[%٪])/giu;
                line.split(inline).forEach((part, i) => {
                    if (i % 2 === 0) {
                        row.append(part);
                    } else {
                        const token = document.createElement("bdi");
                        token.dir = "ltr";
                        token.textContent = part;
                        row.append(token);
                    }
                });
                if (!line) row.append(document.createElement("br"));
                return row;
            }

            function renderSummary() {
                const output = element.querySelector("#summary-text");
                if (!output) return;
                const text = props.value || "";
                const lines = text ? text.split(/\r\n?|\n/) : [];
                output.replaceChildren(...lines.map(renderLine));
                output.scrollTop = 0;
                output.onkeydown = event => {
                    if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === "a") {
                        event.preventDefault();
                        window.getSelection().selectAllChildren(output);
                    }
                };
            }
            watch("value", renderSummary);
            renderSummary();
        """,
    )

    button.click(
        fn=summarizer.summarize_website,
        inputs=[url, language, length, providers, model],
        outputs=summary
    )

if __name__ == "__main__":
    demo.launch(
        share=False,
        css_paths=CSS_PATH,
        footer_links=[],
        head="""<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%23106553'/%3E%3Cpath fill='white' d='M4 13L28 5 18 27 13 18 24 9 10 16Z'/%3E%3C/svg%3E">""",
    )