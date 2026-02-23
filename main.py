import streamlit as st
from langchain.prompts import PromptTemplate
from langchain.llms import CTransformers
from ctransformers import AutoModelForCausalLM
import os

st.set_page_config(
    page_title="AI Blog Generator",
    page_icon='A',
    layout='wide',
    initial_sidebar_state='collapsed',
    menu_items={
        'About': "AI Blog Generator powered by Llama 2"
    }
)

st.markdown("""
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <style>
        .icon-button {
            display: inline-flex;
            align-items: center;
            gap: 8px;
        }
        .icon-button i {
            font-size: 16px;
        }
    </style>
    """, unsafe_allow_html=True)

if 'generated_blogs' not in st.session_state:
    st.session_state.generated_blogs = []

@st.cache_resource
def load_model():
    """Load the Llama 2 model (cached for performance)"""
    try:
        llm = AutoModelForCausalLM.from_pretrained(
            "TheBloke/Llama-2-7B-Chat-GGML",
            model_file="llama-2-7b-chat.ggmlv3.q8_0.bin",
            model_type="llama"
        )
        return llm
    except Exception as e:
        st.error(f"Error loading model: {str(e)}")
        return None

def validate_inputs(input_text, no_words, blog_style):
    """Validate user inputs"""
    errors = []
    
    if not input_text or input_text.strip() == "":
        errors.append("[ERROR] Please enter a blog topic")
    
    if not no_words or no_words.strip() == "":
        errors.append("[ERROR] Please enter the number of words")
    else:
        try:
            words = int(no_words)
            if words < 50:
                errors.append("[ERROR] Word count should be at least 50")
            elif words > 5000:
                errors.append("[ERROR] Word count should not exceed 5000")
        except ValueError:
            errors.append("[ERROR] Word count must be a valid number")
    
    if not blog_style:
        errors.append("[ERROR] Please select a blog style")
    
    return errors

def getLLamaresponse(input_text, no_words, blog_style):
    """Generate blog response from Llama 2 model"""
    
    # Validate inputs
    errors = validate_inputs(input_text, no_words, blog_style)
    if errors:
        for error in errors:
            st.error(error)
        return None
    
    try:
        # Load model
        llm = load_model()
        if llm is None:
            return None
        
        # Prompt Template
        template = """Write a well-structured blog post for a {blog_style} 
about the topic: {input_text}. 
The blog should be approximately {no_words} words long.
Make it engaging, informative, and professional."""
        
        prompt = PromptTemplate(
            input_variables=["blog_style", "input_text", "no_words"],
            template=template
        )
        
        # Generate response
        formatted_prompt = prompt.format(
            blog_style=blog_style,
            input_text=input_text,
            no_words=no_words
        )
        
        response = llm(formatted_prompt)
        return response
        
    except Exception as e:
        st.error(f"Error generating blog: {str(e)}")
        return None





# Main UI
st.markdown('<h1><i class="fas fa-robot"></i> AI Blog Generator</h1>', unsafe_allow_html=True)
st.markdown("Generate professional blogs powered by Llama 2 LLM")
st.divider()

# Main input section
col1, col2 = st.columns([2, 1])

with col1:
    input_text = st.text_input(
        "Edit the Blog Topic",
        placeholder="e.g., Artificial Intelligence in Healthcare",
        key="blog_topic"
    )

with col2:
    no_words = st.number_input(
        "Number of Words",
        min_value=50,
        max_value=5000,
        value=500,
        step=50,
        key="word_count"
    )

# Blog style selection
blog_style = st.selectbox(
    "Writing Style For",
    ('Researchers', 'Data Scientist', 'Common People', 'Students', 'Business Professionals'),
    index=0,
    key="blog_style"
)

# Generate button
col1, col2, col3 = st.columns([1, 1, 2])
with col1:
    submit = st.button("Generate", use_container_width=True)

# Results section
st.divider()

if submit:
    with st.spinner('Processing... Generating your blog...'):
        response = getLLamaresponse(input_text, str(no_words), blog_style)
        
        if response:
            # Store in session state
            st.session_state.generated_blogs.append({
                'topic': input_text,
                'content': response,
                'style': blog_style,
                'words': no_words
            })
            
            # Display results
            st.success("Blog generated successfully!")
            st.divider()
            
            # Display the generated blog
            with st.container(border=True):
                st.markdown(f'<h3><i class="fas fa-file-alt"></i> {input_text}</h3>', unsafe_allow_html=True)
                st.markdown(response)
            
            # Copy and download options
            col1, col2 = st.columns(2)
            with col1:
                st.download_button(
                    label="Download",
                    data=response,
                    file_name=f"blog_{input_text[:30]}.txt",
                    mime="text/plain",
                    use_container_width=True
                )
            
            with col2:
                if st.button("Copy", use_container_width=True):
                    st.info("Blog content copied!")

# Sidebar with information and history
with st.sidebar:
    st.markdown('<h3><i class="fas fa-info-circle"></i> About</h3>', unsafe_allow_html=True)
    st.markdown("""
    **AI Blog Generator** - Powered by Llama 2
    
    Features:
    - Generate professional blogs
    - Multiple writing styles
    - Download generated content
    - Word count customization
    """)
    
    st.divider()
    
    if st.session_state.generated_blogs:
        st.markdown('<h3><i class="fas fa-history"></i> Generation History</h3>', unsafe_allow_html=True)
        for i, blog in enumerate(st.session_state.generated_blogs[-5:], 1):
            st.caption(f"{i}. {blog['topic'][:40]}... ({blog['style']})")
        
        if st.button("Clear History"):
            st.session_state.generated_blogs = []
            st.rerun()