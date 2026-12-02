from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.output_parsers import PydanticOutputParser
from typing import Literal
from pydantic import BaseModel, Field
from langchain_core.runnables import RunnableParallel, RunnableBranch, RunnableLambda

load_dotenv()

model = ChatGoogleGenerativeAI(
    model='gemini-3.5-flash-lite'
)

class feedback(BaseModel):
    feedback: str = Field(description='The original feedback, copied exactly')
    sentiment : Literal['positive', 'negative'] = Field(description='Give the sentiment of the feedback')

parser1 = StrOutputParser()

parser2 = PydanticOutputParser(pydantic_object=feedback)

prompt1 = PromptTemplate(
    template='classify the following feedback into positive or negative \n {feedback} \n {format_instruction}',
    input_variables=['feedback'],
    partial_variables={'format_instruction': parser2.get_format_instructions()}
)

classifier_chain =  prompt1 | model | parser2

prompt2 = PromptTemplate(
    template='write an apppropriate response to this positive feedback \n {feedback}',
    input_variables=['feedback']
)

prompt3 = PromptTemplate(
    template='write an apppropriate response to this negative feedback \n {feedback}',
    input_variables=['feedback']
)

branch_chain = RunnableBranch(
    (lambda x:x.sentiment == 'positive', prompt2 | model | parser1),
    (lambda x:x.sentiment == 'negative', prompt3 | model | parser1),
    RunnableLambda(lambda x: "Could not find sentiment")
)

final_chain = classifier_chain | branch_chain

result = final_chain.invoke({
    'feedback': 'this is a excellent device'
})

print(result)

