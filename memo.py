# ---------------------------------------
# Name: Kashaf Zubair
# Submission Date: 07-Aug-2026
# Project: MemoAI Memory Engine
# ---------------------------------------




import uuid
from datetime import datetime

documents = {}


def upload_document(documents):
    """Uploads a new document to the documents dictionary."""

    file_name = input("Enter the file name: ").strip()

    if file_name == "":
        print("File name cannot be empty.")
        return

    try:
        pages = int(input("Enter the page count: "))

        if pages <= 0:
            print("Page count must be greater than 0.")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    doc_id = str(uuid.uuid4())[:8]

    documents[doc_id] = {
        "file_name": file_name,
        "pages": pages,
        "upload_date": datetime.now().strftime("%Y-%m-%d"),
        "extracted_text": "Placeholder extracted text",
        "chat_history": []
    }

    print(f"Document uploaded successfully! ID: {doc_id}")

    return doc_id


def view_documents(documents):
    """Displays the list of uploaded documents."""

    if not documents:
        print("No documents uploaded yet.")
        return

    print("\nUploaded Documents:")

    for doc_id, doc in documents.items():
        print(
            f"ID: {doc_id}, "
            f"File Name: {doc['file_name']}, "
            f"Pages: {doc['pages']}, "
            f"Upload Date: {doc['upload_date']}"
        )


def view_document_details(documents):
    """Displays the details of a specific document."""

    doc_id = input("Enter the document ID to view details: ").strip()

    if doc_id not in documents:
        print("Document not found.")
        return

    doc = documents[doc_id]

    print(f"\nDocument Details (ID: {doc_id}):")
    print(f"File Name: {doc['file_name']}")
    print(f"Pages: {doc['pages']}")
    print(f"Upload Date: {doc['upload_date']}")
    print(f"Extracted Text: {doc['extracted_text']}")
    print(f"Chat History: {doc['chat_history']}")


def search_documents(documents, keyword):
    """Searches file names for a keyword and returns matching document IDs."""

    if keyword.strip() == "":
        return []

    keyword = keyword.lower()
    matches = []

    for doc_id, doc in documents.items():
        if keyword in doc["file_name"].lower():
            matches.append(doc_id)

    return matches


def ask_question(documents, doc_id, question):
    """Generates a placeholder answer for a document."""

    if doc_id not in documents:
        return "Document not found."

    if question.strip() == "":
        return "Question cannot be empty."

    answer = (
        f"This is a placeholder AI response for your question "
        f"'{question}' about '{documents[doc_id]['file_name']}'."
    )

    return answer


def save_chat_history(documents, doc_id, question, answer):
    """Save the chat history for a document."""

    if doc_id not in documents:
        return False

    chats = {
        "question": question,
        "answer": answer,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    documents[doc_id]["chat_history"].append(chats)

    return True


def view_chat_history(documents, doc_id):
    """Display the chat history of the uploaded document."""

    if doc_id not in documents:
        print("Document not found.")
        return

    history = documents[doc_id]["chat_history"]

    if not history:
        print("No Previous history available for this document.")
        return

    print(f"\nChat History for {documents[doc_id]['file_name']}:")

    index = 1

    for chat in history:
        print(f"\nConversation {index}")
        print(f"Question : {chat['question']}")
        print(f"Answer   : {chat['answer']}")
        print(f"Timestamp: {chat['timestamp']}")
        index += 1


def delete_document(documents):
    """Delete the uploaded document."""

    doc_id = input("Enter the doc ID to delete the document: ").strip()

    if doc_id not in documents:
        print("Document not found.")
        return

    del documents[doc_id]

    print("Document deleted Successfully!")


def show_statistics(documents):
    """Display overall statistics."""

    total_documents = len(documents)
    total_pages = 0
    total_chats = 0

    for doc in documents.values():
        total_pages += doc["pages"]
        total_chats += len(doc["chat_history"])

    if total_documents == 0:
        average_pages = 0
    else:
        average_pages = total_pages / total_documents

    print("\nStatistics")
    print(f"Total Documents : {total_documents}")
    print(f"Total Pages     : {total_pages}")
    print(f"Average Pages   : {average_pages:.2f}")
    print(f"Total Chats     : {total_chats}")