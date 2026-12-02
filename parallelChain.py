from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

load_dotenv()

model1 = ChatGoogleGenerativeAI(
    model='gemini-3.5-flash-lite'
)

model2 = ChatAnthropic(
    model="claude-sonnet-4-5"
)

prompt1 = PromptTemplate(
    template='Generate short and simple notes from the following {text}',
    input_variables=['text']
)

prompt2 = PromptTemplate(
    template='Generate 5 short questions from the following {text}',
    input_variables=['text']
)

prompt3 = PromptTemplate(
    template='merge the following ntes and quiz into a single document \n notes -> {notes} and quiz -> {quiz}',
    input_variables=['notes', 'quiz']
)

parser = StrOutputParser()

parallel_chain = RunnableParallel({
    'notes' : prompt1 | model1 | parser,
    'quiz' : prompt2 | model2 | parser
})

merged_chain = prompt3 | model1 | parser

chain = parallel_chain | merged_chain

text = """
Artificial Intelligence (AI) is a branch of computer science that focuses on 
creating machines capable of performing tasks that typically require human 
intelligence.

Machine Learning is a subset of AI that allows computers to learn from data 
without being explicitly programmed. It uses algorithms to identify patterns 
and make predictions.

Deep Learning is a subset of Machine Learning that uses artificial neural 
networks with multiple layers to process complex data such as images, audio, 
and text.

Natural Language Processing (NLP) enables computers to understand, interpret, 
and generate human language. It is widely used in chatbots, translation tools, 
and virtual assistants.

Generative AI is a type of AI that can generate new content, including text, 
images, music, and code. Examples include ChatGPT and Gemini.
"""

result = chain.invoke({'text' : text})
print(result)