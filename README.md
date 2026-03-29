# Strands Multi-Agent Text & Image Processing System


## Project Overview

This project demonstrates a Multi-Agent System built using the **AWS Strands** framework integrated with Azure OpenAI. The system supports both:

1. Text-based sequential agent execution
2. Image-based analysis and summarization

The application is implemented in two modes:

- Console-based execution (main.py)
- Streamlit-based UI execution (app.py)

Both modes use the same agent graph logic. The Streamlit interface simply replaces console interaction with a web-based UI.

---

## Key Features

### 1. Text Processing Pipeline
A sequential multi-agent workflow:

- Adder Agent  
  Adds 10 to a given number and outputs only the result.

- Creative Agent  
  Generates a short 3-line story using the calculated number.

Flow:
User Input → Adder Agent → Creative Agent → Final Output


### 2. Image Processing Pipeline
A sequential multi-agent workflow:

- Image Analyzer Agent  
  Analyzes the provided image along with a user question.

- Summarizer Agent  
  Summarizes the analysis result into a refined response.

Flow:
User Question + Image → Image Analyzer → Summarizer → Final Output

---

## Folder Structure

```
strands-multimodal-agent-system/
│
├── agents_app/
│     ├── main.py        # Console-based multi-agent execution
│     └── app.py         # Streamlit UI wrapper for the same graphs
│
└── README.md
```

---

## File Descriptions

### main.py

Responsible for:

- Loading environment variables
- Initializing Azure OpenAI model
- Creating Strands Agents
- Building Graph workflows using GraphBuilder
- Running interactive console loop

This file builds:

- graph_text → Text-based sequential workflow
- graph → Image-based sequential workflow

### app.py

Provides a simple Streamlit UI that:

- Imports graph_text and graph from main.py
- Accepts user text input
- Accepts image upload
- Displays execution details
- Displays final agent outputs

No agent logic is modified in this file.

---

## Installation & Setup

### 1. Clone the Repository

```
git clone <your-repository-url>
cd strands-multimodal-agent-system
```


### 2. Create Virtual Environment

```
python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate  # Mac/Linux
```


### 3. Install Dependencies

```
pip install strands streamlit python-dotenv
```

Install Azure OpenAI compatible packages if required by your setup.


### 4. Configure Environment Variables

Create a `.env` file in the root directory:

```
OPENAI_API_KEY=your_api_key
GPT_BASE_URL=https://your-resource-name.openai.azure.com/
GPT_API_VERSION=your_api_version
MODEL_NAME=your_deployment_name
```

---

## Running the Application

### Run Console Mode

```
python agents_app/main.py
```

You can choose between:
- text
- image


### Run Streamlit UI

```
streamlit run agents_app/app.py
```

This launches a browser-based UI.

---

## Execution Flow Architecture

### Text Workflow Graph

Entry Point: adder_node  
Edge: adder_node → creative_node

Sequential execution ensures that:
- The output of the Adder Agent becomes the input to the Creative Agent.


### Image Workflow Graph

Entry Point: image_analyzer  
Edge: image_analyzer → summarizer

Sequential execution ensures:
- The analysis result is passed to the Summarizer Agent.


---

## Use Cases

This project can serve as:

- A reference architecture for multi-agent systems
- A template for multimodal AI applications
- A foundation for more advanced routing-based agent systems
- A learning project for Strands framework users

---

End of README

