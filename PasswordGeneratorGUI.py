import random
import string
import customtkinter as ctk

root = ctk.CTk()
root.title("Password Generator")
root.geometry("825x600")

num_of_characters = ctk.CTkEntry(root, width=60, font=("Arial", 18), justify="center")
num_of_characters.grid(row=1, column=0, padx=225, pady=10)
num_of_characters.insert(0,"0")

def copy_password(copied_password):
    root.clipboard_clear()
    root.clipboard_append(copied_password)
    directing_label.configure(text="Copied to clipboard!")
    root.after(2000, lambda: directing_label.configure(text="Enter the number of characters for your password:"))

def generate_password(num_of_characters_input):
    if not num_of_characters_input or num_of_characters_input.strip() == "":
        password_label.configure(text="Please enter a number!")
        return
    
    try:
        num_of_characters_input = int(num_of_characters_input)
        if num_of_characters_input < 3:
            password_label.configure(text="Password must be at least 3 characters long!")
            return
        if num_of_characters_input > 128:
            password_label.configure(text="Password length cannot exceed 128 characters!")
            return
        
        include_letters = letters_checkbox.get()
        include_nums = numbers_checkbox.get()
        include_specs = special_characters_checkbox.get()
        
        if not include_letters and not include_nums and not include_specs:
            password_label.configure(text="Please select at least one character type!")
            return
        
        char_pool = []
        password_list = []
        
        if include_letters:
            char_pool.extend(list(string.ascii_letters))
            password_list.append(random.choice(string.ascii_letters))
            
        if include_nums:
            char_pool.extend(list("0123456789"))
            password_list.append(str(random.randint(0, 9)))
            
        if include_specs:
            special_chars = ['!','@','#','$','%','^','&','*']
            char_pool.extend(special_chars)
            password_list.append(random.choice(special_chars))
            
        while len(password_list) < num_of_characters_input:
            password_list.append(random.choice(char_pool))
            
        random.shuffle(password_list)
        password = ''.join(password_list)
        
        password_label.configure(text="Your password is: " + password)
        num_of_characters.delete(0, "end")
        num_of_characters.insert(0, "0")
        
    except ValueError:
        password_label.configure(text="Please enter a whole number (e.g., 12, 20, etc.)")

password_label = ctk.CTkLabel(root, text="", font=("Arial", 18), justify="center")
password_label.grid(row=3, column=0, pady=10, padx=225)

directing_label = ctk.CTkLabel(root, text="Enter the number of characters for your password:", font=("Arial", 18), justify="center")
directing_label.grid(row=0, column=0, pady=10, padx=225)

copy_btn = ctk.CTkButton(
    root,
    text="Copy Password",
    command=lambda: copy_password(copied_password=password_label.cget("text").replace("Your password is: ", "")),
    font=("Arial", 18, "bold"),
    fg_color="#3498db",
    hover_color="#2980b9"
)
copy_btn.grid(row=4, column=0, pady=10, padx=225)

letters_checkbox = ctk.CTkCheckBox(
    root,
    text="Include Letters",
    font=("Arial", 18),
    onvalue = True,
    offvalue = False
)
letters_checkbox.grid(row=5, column=0, pady=10, padx=225)
letters_checkbox.select()

numbers_checkbox = ctk.CTkCheckBox(
    root,
    text="Include Numbers",
    font=("Arial", 18),
    onvalue = True,
    offvalue = False
)
numbers_checkbox.grid(row=6, column=0, pady=10, padx=225)

special_characters_checkbox = ctk.CTkCheckBox(
    root,
    text="Include Special Characters",
    font=("Arial", 18),
    onvalue = True,
    offvalue = False
)
special_characters_checkbox.grid(row=7, column=0, pady=10, padx=225)

generatebtn = ctk.CTkButton(
        root,
        text="Generate Password",
        command=lambda: generate_password(num_of_characters.get())
    )
generatebtn.grid(row=2, column=0, pady=10, padx=225)

root.mainloop()