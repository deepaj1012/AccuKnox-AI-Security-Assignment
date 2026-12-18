
# Assignment 2 - AI and Security Concepts

## Question 1: Self-Assessment

A = Can independently write code.
B = Can write code with supervision.
C = Little or no practical understanding.

Technology:  Rating 
 LLM : C 
 Deep Learning : C 
 AI : C 
 Machine Learning : C 

## Question 2: High-Level Architecture of an LLM Chatbot

An LLM-based chatbot consists of a user interface, backend server, prompt processing system and a Large Language Model.

1. User Interface: The user enters a question through a web or mobile application.
2. Backend Server: Receives the request and validates the input.
3. Prompt Processing: Combines the user's question with system instructions and relevant context.
4. LLM Model: Processes the prompt and generates a response.
5. Response Generation: The backend receives the response and sends it back to the user interface.

Security considerations:

- Authentication and authorization to prevent unauthorized access.
- Input validation to handle unsafe inputs.
- Protection against prompt injection attacks.
- Rate limiting to prevent excessive API requests.
- Output validation to reduce unsafe responses.
- Secure handling of API keys and sensitive information.

## Question 3: Vector Databases

A vector database is a specialized database used to store and search vector embeddings. Embeddings are numerical representations of information such as text, images or documents.

Vector databases support similarity search, which helps retrieve information based on semantic meaning instead of only exact keyword matching.

Hypothetical Problem:

Suppose a company wants to develop an AI chatbot that answers employee questions using company policy documents.

The documents can be converted into embeddings and stored in a vector database. When an employee asks a question, the system searches for relevant document sections and provides them as context to the LLM to generate an answer.

My Choice: ChromaDB

I would choose ChromaDB because:

1. It is open-source and easy to get started with.
2. It integrates well with Python applications.
3. It supports similarity search and metadata filtering.
4. It is suitable for developing and testing a document-based chatbot.

Therefore, ChromaDB would be a suitable choice for this hypothetical project.
