from memo import *


def main_menu():

    while True:

        print("\n====== Memo AI ========")
        print("1. Upload Documents")
        print("2. View Documents")
        print("3. View Document Details")
        print("4. Search Documents")
        print("5. Ask Questions")
        print("6. View Chat History")
        print("7. Delete Documents")
        print("8. Show Statistics")
        print("9. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            upload_document(documents)

        elif choice == "2":
            view_documents(documents)

        elif choice == "3":
            view_document_details(documents)

        elif choice == "4":

            keyword = input("Enter keyword: ").strip()
            results = search_documents(documents, keyword)

            if results:
                print("\nMatching Documents:")

                for doc_id in results:
                    print(f"{doc_id} - {documents[doc_id]['file_name']}")

            else:
                print("No matching documents found.")

        elif choice == "5":

            question = input("Enter your question: ").strip()
            doc_id = input("Enter the document ID: ").strip()

            answer = ask_question(documents, doc_id, question)

            print(answer)

            if doc_id in documents:
                save_chat_history(documents, doc_id, question, answer)

        elif choice == "6":

            doc_id = input("Enter the document ID: ").strip()
            view_chat_history(documents, doc_id)

        elif choice == "7":

            delete_document(documents)

        elif choice == "8":

            show_statistics(documents)

        elif choice == "9":

            print("Thank you for using MemoAI!")
            break

        else:
            print("Invalid choice. Please try again!.")


if __name__ == "__main__":
    main_menu()