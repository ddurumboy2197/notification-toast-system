import tkinter as tk
from tkinter import messagebox

class NotificationToast:
    def __init__(self, root):
        self.root = root
        self.root.withdraw()  # Hide the main window

    def show_success(self, message):
        messagebox.showinfo("Success", message)

    def show_error(self, message):
        messagebox.showerror("Error", message)

    def show_info(self, message):
        messagebox.showinfo("Info", message)

def main():
    root = tk.Tk()
    root.title("Notification Toast System")
    toast = NotificationToast(root)

    # Test the notification toast system
    toast.show_success("Operation successful!")
    toast.show_error("Operation failed!")
    toast.show_info("Some information...")

    root.mainloop()

if __name__ == "__main__":
    main()
```

Kodni ishlatish uchun, siz Python ni o'rnatib, terminalda quyidagilarni yozib bering:

```bash
python notification_toast.py
```

Bu, notification toast systemni ochadi va unda uchta turdagi xabarlar paydo bo'ladi: muvaffaqiyatli, xatolik va ma'lumot.
