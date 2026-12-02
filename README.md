LangChain Chains

1. What Are Chains?

A chain in LangChain connects multiple components, such as prompts, language models, and output parsers, into a single workflow.

Instead of executing each component separately, we connect them so that the output of one component becomes the input of the next.

Example:

Input → Prompt Template → LLM → Output Parser → Final Output

LangChain uses the pipe operator (|) to connect components.

chain = prompt | model | parser
result = chain.invoke({"topic": "Artificial Intelligence"})

Why Do We Use Chains?

* Automation: Connect multiple operations into one workflow.
* Reusability: Define a workflow once and use it with different inputs.
* Readability: Organise complex LLM applications.
* Data Flow: Automatically pass outputs between components.
* Flexibility: Combine sequential, parallel, and conditional execution.

⸻

2. Types of Chains

A. Sequential Chain

A sequential chain executes components one after another.

The output of the first component becomes the input of the second component.

Flow:

Input → Prompt 1 → Model 1 → Prompt 2 → Model 2 → Output

Use Cases:

* Generate a summary and then translate it.
* Extract information and then classify it.
* Generate an answer and then format it.
* Build multi-step AI workflows.

Two Important Operators / Methods:

Method	Purpose
`	`
.invoke(input)	Executes the complete chain.

Example:

chain = prompt1 | model | parser
result = chain.invoke({
    "topic": "Machine Learning"
})

B. Parallel Chain (RunnableParallel)

A parallel chain executes multiple independent runnables using the same input.

Their outputs are collected into a dictionary.

Flow:

                  ┌→ Runnable A ─┐
Input ────────────┼→ Runnable B ─┼→ Dictionary
                  └→ Runnable C ─┘

Use Cases:

* Generate a summary and sentiment analysis simultaneously.
* Extract different information from the same document.
* Generate titles, summaries, and keywords independently.
* Reduce waiting time when tasks do not depend on each other.

Two Important Methods / Function Calls:

Method	Purpose
RunnableParallel({...})	Executes multiple runnables in parallel.
.invoke(input)	Executes the parallel workflow.

Example:

from langchain_core.runnables import RunnableParallel
parallel_chain = RunnableParallel({
    "summary": summary_chain,
    "sentiment": sentiment_chain
})
result = parallel_chain.invoke({
    "review": "The product is excellent!"
})
print(result["summary"])
print(result["sentiment"])

Important: The result of RunnableParallel is a dictionary containing the outputs of all the runnables.

C. Conditional Chain (RunnableBranch)

A conditional chain selects which runnable to execute based on a condition.

It allows an application to follow different paths depending on the input or an earlier result.

Flow:

                  ┌─ Condition A → Chain A
Input / Result ───┼─ Condition B → Chain B
                  └─ Default     → Chain C

Use Cases:

* Route positive and negative reviews to different workflows.
* Send technical questions to a technical prompt.
* Route queries to different LLM models.
* Build intelligent chatbot routing systems.

Two Important Methods / Function Calls:

Method	Purpose
RunnableBranch((condition, runnable), ..., default)	Defines conditional execution paths.
.invoke(input)	Executes the selected branch.

Example:

from langchain_core.runnables import RunnableBranch
branch = RunnableBranch(
    (
        lambda x: x["sentiment"] == "positive",
        positive_chain
    ),
    (
        lambda x: x["sentiment"] == "negative",
        negative_chain
    ),
    neutral_chain
)
result = branch.invoke({
    "sentiment": "positive",
    "text": "I love this product!"
})

Important:

* Conditions are checked in order.
* The first matching condition executes.
* If no condition matches, the default chain executes.
* The default runnable is supplied as the final argument.

⸻

3. Other Useful Runnable Components

A. RunnableLambda

Converts a normal Python function into a LangChain runnable.

Example:

from langchain_core.runnables import RunnableLambda
uppercase = RunnableLambda(
    lambda text: text.upper()
)

Use Cases:

* Custom Python processing.
* Text transformations.
* Mathematical calculations.
* Adding custom logic between chain components.

B. RunnablePassthrough

Passes the input through unchanged.

Example:

from langchain_core.runnables import RunnablePassthrough
chain = RunnablePassthrough()

Use Cases:

* Preserve original input.
* Pass data through a chain without modifying it.
* Keep original information available alongside parallel results.

⸻

4. Quick Comparison

Feature	Sequential	Parallel	Conditional
Execution	One after another	Concurrent independent tasks	Based on conditions
Input	Previous output	Same input to each runnable	Input evaluated against conditions
Output	Final step output	Dictionary	Selected branch output
Main Component	|	RunnableParallel	RunnableBranch
Best For	Multi-step workflows	Independent tasks	Decision-making and routing

⸻

5. Important LangChain Runnable Methods

Method	Purpose
invoke(input)	Executes a runnable once.
batch(inputs)	Executes a runnable on multiple inputs.
stream(input)	Streams output chunks as they become available.
ainvoke(input)	Executes a runnable asynchronously.
|	Connects runnables sequentially.

⸻

6. Key Takeaways

1. Sequential: Use when one task depends on the previous task’s output.
2. Parallel: Use when multiple independent tasks can run simultaneously.
3. Conditional: Use when the application needs to make decisions and choose different execution paths.
4. RunnableParallel helps execute multiple independent workflows.
5. RunnableBranch helps implement conditional routing.
6. RunnableLambda allows custom Python functions inside chains.
7. invoke() executes a runnable, while | connects multiple runnables.

Remember: These Runnable patterns are important building blocks for developing advanced LangChain applications, including chatbots, research assistants, and RAG systems.