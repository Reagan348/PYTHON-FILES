file_to_read = input("Hey! Enter the name of the file you want me to read: ")

try:
    # Step 2: Open and read the file
    with open(file_to_read, "r") as f:
        text = f.read()
    
    # Step 3: Modify the text (let's make it uppercase for fun)
    modified_text = text.upper()
    
    # Step 4: Ask where to save the modified version
    new_file_name = input("Cool! What should I name the new file for the modified text? ")
    
    # Step 5: Save the modified text
    with open(new_file_name, "w") as f:
        f.write(modified_text)
    
    # Step 6: Let the user know it worked
    print(f"All done! Your modified file is saved as '{new_file_name}'.")

# Error handling for missing file
except FileNotFoundError:
    print(f"Oops! I can't find a file called '{file_to_read}'. Are you sure it exists?")

# Error handling for permission issues
except PermissionError:
    print("Uh-oh! I don't have permission to read or write this file.")

# Catch-all for other file errors
except IOError:
    print("Hmm… something went wrong while reading or writing the file.")