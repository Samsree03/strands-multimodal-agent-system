import streamlit as st
from strands.types.content import ContentBlock
from main import graph_text, graph


st.title("Strands Multi-Agent Demo (Text / Image)")

if "image_bytes" not in st.session_state:
    st.session_state.image_bytes = None

choice = st.radio("Choose Input Type:", ["Text", "Image"])

# ---------------- TEXT MODE ----------------
if choice == "Text":
    number_input = st.text_input("Enter a number")

    if st.button("Run Text Graph"):
        if not number_input.strip():
            st.warning("Please enter a number.")
        else:
            result_text = graph_text(number_input)

            st.write("## Graph Execution Details")
            st.write("Status:", result_text.status)
            st.write("Execution Order:", [n.node_id for n in result_text.execution_order])
            st.write("Total Nodes:", result_text.total_nodes)
            st.write("Completed Nodes:", result_text.completed_nodes)
            st.write("Failed Nodes:", result_text.failed_nodes)
            st.write("Token Usage:", result_text.accumulated_usage)

            st.write("## Node Outputs")
            for node_name, node_result in result_text.results.items():
                st.write(f"### Output from {node_name}")
                if node_result.result:
                    st.write(node_result.result)
                else:
                    st.write("(No output)")


# ---------------- IMAGE MODE ----------------
if choice == "Image":
    uploaded_file = st.file_uploader("Upload an image (png)", type=["png"])

    if uploaded_file is not None:
        st.session_state.image_bytes = uploaded_file.read()
        st.image(st.session_state.image_bytes, caption="Uploaded Image")

    image_question = st.text_input("Ask something about the image")

    if st.button("Run Image Graph"):
        if not st.session_state.image_bytes:
            st.warning("Please upload an image first.")
        elif not image_question.strip():
            st.warning("Please enter a question.")
        else:
            content_blocks = [
                ContentBlock(text=image_question),
                ContentBlock(
                    image={
                        "format": "png",
                        "source": {"bytes": st.session_state.image_bytes},
                    }
                ),
            ]

            result = graph(content_blocks)

            st.write("## Graph Execution Details")
            st.write("Status:", result.status)
            st.write("Execution Order:", [n.node_id for n in result.execution_order])
            st.write("Total Nodes:", result.total_nodes)
            st.write("Completed Nodes:", result.completed_nodes)
            st.write("Failed Nodes:", result.failed_nodes)
            st.write("Execution Time (ms):", result.execution_time)
            st.write("Token Usage:", result.accumulated_usage)

            st.write("## Node Outputs")
            for node_name, node_result in result.results.items():
                st.write(f"### Output from {node_name}")
                if node_result.result:
                    st.write(node_result.result)
                else:
                    st.write("(No output)")

            final_output = result.results["summarizer"].result
            st.success(final_output)