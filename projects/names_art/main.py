import pyfiglet


def main():
    # קלט מהמשתמש
    user_input = input("Enter your Name or any word (in English only): ")
    
    # יצירת אמנות טקסט מהקלט
    ascii_art = pyfiglet.figlet_format(user_input)
    
    # הדפסת התוצאה למסך
    print("\n--- Here is your ASCII Art! ---")
    print(ascii_art)
    print("--------------------------------")

if __name__ == "__main__":
    main()