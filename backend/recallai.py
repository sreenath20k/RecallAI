import os

while True:

    print("\n=========================")
    print("      RecallAI")
    print("=========================")
    print("1. Process Chat File")
    print("2. Build Memory Index")
    print("3. Ask Questions")
    print("4. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        print("\nProcessing chat file...\n")

        os.system("python backend/parser.py")
        os.system("python backend/chunk_messages.py")

        print("\nChat processing completed!")

    elif choice == "2":

        print("\nBuilding memory index...\n")

        os.system("python backend/build_chunk_index.py")

        print("\nMemory index built successfully!")

    elif choice == "3":

        print("\nLaunching RecallAI Assistant...\n")

        os.system("python backend/rag_search.py")

    elif choice == "4":

        print("\nGoodbye!")
        break

    else:

        print("\nInvalid choice. Try again.")