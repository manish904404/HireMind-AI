from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from ..config.settings import Config

class LLMService:
    def __init__(self):
        self.llm = ChatGroq(
            groq_api_key=Config.GROQ_API_KEY,
            model_name=Config.LLM_MODEL
        )

    def create_analysis_chain(self, retriever, format_docs_func):
        """
        Create RAG chain for resume analysis.

        Args:
            retriever: Vectorstore retriever
            format_docs_func: Function to format documents

        Returns:
            Chain: RAG chain for analysis
        """
        prompt = ChatPromptTemplate.from_template("""
You are an Expert AI Hiring Assistant.

Analyze the resume according to job requirements.

Job Requirements:
{question}

Resume Context:
{context}

Return ONLY markdown table format.

| Category | Details |
|----------|----------|
| Match Percentage | |
| Technical Skills Match | |
| Missing Skills | |
| Candidate Strengths | |
| Candidate Weaknesses | |
| Experience Level | |
| Education | |
| Certifications | |
| Projects | |
| Hiring Recommendation | |
| Final Decision | |
| Reason | |

Rules:
- Professional HR format
- No paragraph output
- Keep concise
""")

        rag_chain = (
            {
                "context": retriever | format_docs_func,
                "question": lambda x: x
            }
            | prompt
            | self.llm
            | StrOutputParser()
        )

        return rag_chain

    def create_chat_chain(self, retriever, format_docs_func):
        """
        Create chain for resume chat.

        Args:
            retriever: Vectorstore retriever
            format_docs_func: Function to format documents

        Returns:
            Chain: Chat chain
        """
        def chat_prompt_func(inputs):
            query, context = inputs["query"], inputs["context"]
            return f"""
You are an AI Resume Assistant.
Answer only from resume context.

Question:
{query}

Resume Context:
{context}
"""

        chat_chain = (
            {
                "query": lambda x: x,
                "context": retriever | format_docs_func
            }
            | chat_prompt_func
            | self.llm
        )

        return chat_chain

    def invoke_simple(self, prompt):
        """
        Simple LLM invocation.

        Args:
            prompt (str): Prompt text

        Returns:
            Response: LLM response
        """
        return self.llm.invoke(prompt)