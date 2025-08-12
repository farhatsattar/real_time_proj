import os

import traceback
traceback.print_exc()


def create_file(filename):
    try:
      with open(filename, 'x') as file:
        
       print(f"File '{filename}' created successfully.")
    except FileExistsError:
        print(f"File '{filename}' already exists.")

    except Exception as e:
        print(f"An error occurred: {e}")

def view_all_files():
       files = os.listdir('.')
       if not files:
           print("No files found in the current directory.")
       else:
           print("Files in the current directory:")

           for filename in files:
              print(filename)


def delete_file(filename):
    try:
        os.remove(filename)
        print(f"File '{filename}' deleted successfully.")
    except FileNotFoundError:
        print(f"File '{filename}' does not exist.")
    except Exception as e:
        print(f"An error occurred: {e}")

def edit_file(filename):
    try:        
        with open(filename, 'a') as f:
          content = input("Enter new content to append: ")
          f.write(content + '\n')
          print(f"content  added to '{filename}'  successfully.")
    except FileNotFoundError:
        print(f"File '{filename}' does not exist.")
    except Exception as e:
        print(f"An error occurred: {e}")

def read_file(filename):
    try:        
        with open(filename, 'r') as file:
            content = file.read()
        print(f"Content of the file '{filename}':\n{content}")
    except FileNotFoundError:
        print(f"File '{filename}' does not exist.")
    except Exception as e:
        print(f"An error occurred: {e}")
 

def main():
    while True:
        print("\nFile Management System")
        print("1. Create File")
        print("2. View All Files")
        print("3. Delete File")
        print("4. Edit File")
        print("5. Read File")
        print("6. Exit")
        choice = input("Enter your choice (1-6): ")
        if choice == '1':
            filename = input("Enter the filename to create: ")
            create_file(filename)
        elif choice == '2':
            view_all_files()
        elif choice == '3':
            filename = input("Enter the filename to delete: ")
            delete_file(filename)
        elif choice == '4':
            filename = input("Enter the filename to edit: ")
            edit_file(filename)
        elif choice == '5':
            filename = input("Enter the filename to read: ")
            read_file(filename)
        elif choice == '6':
            print("Exiting the File Management System.")
            break
        else:
            print("Invalid choice. Please try again.")
        
    
if __name__ == "__main__":
    main()