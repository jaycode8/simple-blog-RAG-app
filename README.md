# Simple blog RAG application

The application uses `Google's gemini model` as the `llm`. 

## sample output

```commandline
Creating vector store...
Successfully loaded document from https://medium.com/@ananiann/mastering-django-rest-framework-a-comprehensive-guide-to-authentication-serialization-and-650eed9b01a6
Total characters loaded: 14928
Split blog post into 19 sub-documents (chunks).
Vector store created successfully.
User Question: What is deserialization?
Retrieving documents for question: 'What is deserialization?'
Generating answer using the LLM...

--- Retrieved Context ---
Document 1: Mastering Django Rest Framework: A Comprehensive Guide to Authentication, Serialization, and RESTful API Development | by Aulia | MediumSitemapOpen in appSign upSign inMedium LogoWriteSign upSign inMa...
Document 2: by DRF simplifies this process, reducing the need for explicit field definitions.2. Handling Complex Data RelationshipsDRF excels in managing relationships between models, allowing you to represent co...
Document 3: traversed the foundations of Django Rest Framework (DRF), including authentication, authorization, and data serialization, the next stride is to embark on the creation of a RESTful API from scratch. T...
Document 4: grants access based on specific user attributes.Here, the CustomPermission class allows access only to users with email addresses ending in '@example.com'.4. Intersection of Authentication and Authori...

==================================================

--- Final Answer ---
Based on the provided text, deserialization is the process of converting incoming data into complex types.  DRF's validation capabilities ensure that incoming data adheres to predefined rules during this process.

==================================================


```