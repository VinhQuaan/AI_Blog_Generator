# AI Blog Generator

A powerful web application for automatically generating professional blog posts using Llama 2 AI model.

## Features

- ✓ Automatic AI blog generation using Llama 2
- ✓ Multiple writing styles (Researchers, Data Scientists, Common People, Students, Business Professionals)
- ✓ Customizable word count (50-5000 words)
- ✓ Download blog posts as text files
- ✓ Generation history tracking
- ✓ User-friendly interface (Streamlit)
- ✓ GPU acceleration support

## Requirements

- Python 3.8+
- CUDA 11.4+ (optional, for GPU acceleration)

## Installation

### 1. Navigate to project directory

```bash
cd your/project/directory
```

### 2. Create virtual environment

**Option A: Using venv (Python built-in)**

```bash
python -m venv venv

# On Linux/Mac
source venv/bin/activate

# On Windows
venv\Scripts\activate
```

**Option B: Using Conda**

```bash
# Create conda environment
conda create -n blog-generator python=3.8

# Activate conda environment
conda activate blog-generator
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

Or with conda:

```bash
conda install -r requirements.txt
```

### 4. Download Llama 2 model (first time)

The model will be automatically downloaded when you run the application for the first time.

**Note:** Model file (`llama-2-7b-chat.ggmlv3.q8_0.bin`) is approximately 7GB

## Running the Application

```bash
streamlit run main.py
```

The application will open at: `http://localhost:8501`

## How to Use

1. **Enter blog topic** - Type the topic for your blog post
2. **Select word count** - Choose blog length (50-5000 words)
3. **Choose writing style** - Select your target audience
4. **Click Generate** - Wait for AI to generate the blog
5. **Download or Copy** - Save the blog or copy its content

## Screenshots

### Main Interface
![Main Interface](./screenshots/main-interface.png)

The main page where you input your blog topic, select word count, and choose writing style.

### Generated Blog
![Generated Blog](./screenshots/generated-blog.png)

Example of AI-generated blog with download and copy options.

### Generation History
![Generation History](./screenshots/history.png)

View your previously generated blogs and clear history.

## Project Structure

```
AI_Blog_Generator/
├── main.py              # Main application file
├── requirements.txt     # Dependency list
└── README.md           # This documentation file
```

## Model Information

- **Llama 2 7B Chat GGML** - Open-source model from Meta
- **Source:** TheBloke (Hugging Face)
- **Size:** ~7GB
- **Format:** GGML (optimized for CPU and GPU)


## Dependencies

| Library | Version | Purpose |
|---------|---------|---------|
| streamlit | 1.28.1 | Web framework |
| langchain | 0.0.352 | LLM framework |
| ctransformers | 0.2.27 | Model inference |
| torch | 2.0.1 | Deep learning |
| pydantic | 2.5.0 | Data validation |


## Version History

### v1.0.0 (Current)
- Core blog generation feature
- 5 writing styles support
- Text file download
- Generation history
- GPU/CPU support
