from tkinter import *
from tkinter import messagebox
from datetime import datetime
import json
import os

# ================= WINDOW =================
root = Tk()
root.title("School Supplies Inventory System")
root.geometry("900x540")
root.configure(bg="#f3f3f3")
# ================= PRODUCTS STORAGE =================

products = []
reports = []

# LOAD PRODUCTS FROM FILE
if os.path.exists("products.json"):

    with open("products.json", "r") as file:
        products = json.load(file)

# LOAD REPORTS
if os.path.exists("reports.json"):

    with open("reports.json", "r") as file:
        reports = json.load(file)

# ================= PASSWORD =================
SYSTEM_PIN = "1123"
show_password = False

# ================= TOGGLE PASSWORD =================
def toggle_password():
    global show_password

    if show_password:
        pin_entry.config(show="•")
        eye_btn.config(text="👁")
        show_password = False
    else:
        pin_entry.config(show="")
        eye_btn.config(text="🙈")
        show_password = True

# ================= ENTER SYSTEM =================
def enter_system():
    pin = pin_entry.get()

    if pin == SYSTEM_PIN:
        messagebox.showinfo(
            "Access Granted",
            "Welcome to School Supplies System!"
        )

        # OPEN DASHBOARD
        open_dashboard()

    else:
        messagebox.showerror(
            "Access Denied",
            "Incorrect PIN!"
        )
# ================= LOAD LOGO =================
logo_img = PhotoImage(file="logo(2)-cropforme.com.png")

# Resize logo
header_logo = logo_img.subsample(7, 7)
card_logo = logo_img.subsample(8, 8)

# ================= HEADER =================
header = Frame(
    root,
    bg="#ff7900",
    height=135
)
header.pack(fill=X)

# ================= HEADER CIRCLE =================
logo_canvas = Canvas(
    header,
    width=110,
    height=110,
    bg="#ff7900",
    highlightthickness=0
)
logo_canvas.place(x=145, y=12)

# White Circle
logo_canvas.create_oval(
    5, 5, 105, 105,
    fill="white",
    outline="white"
)

# Put Logo Image
logo_canvas.create_image(
    55, 55,
    image=header_logo
)
# ================= HEADER TITLE =================
title_label = Label(
    header,
    text="SCHOOL SUPPLIES INVENTORY SYSTEM",
    font=("Arial", 35, "bold"),
    fg="white",
    bg="#ff7900"
)
title_label.place(x=285, y=40)

# ================= MAIN CARD =================
card = Frame(
    root,
    bg="white",
    width=400,
    height=500
)
card.place(relx=0.5, rely=0.58, anchor=CENTER)

card.config(
    highlightbackground="#dddddd",
    highlightthickness=1
)

# ================= CARD CIRCLE =================
card_circle = Canvas(
    card,
    width=110,
    height=110,
    bg="white",
    highlightthickness=0
)
card_circle.place(x=145, y=1)

# Light Gray Circle
card_circle.create_oval(
    5, 5, 105, 105,
    fill="#f3f4f6",
    outline="#f3f4f6"
)

# Put Logo Image
card_circle.create_image(
    55, 55,
    image=card_logo
)
# ================= WELCOME =================
welcome = Label(
    card,
    text="Welcome!",
    font=("Arial", 22, "bold"),
    fg="#111827",
    bg="white"
)
welcome.place(x=135, y=110)

# ================= DESCRIPTION =================
desc1 = Label(
    card,
    text="Enter your PIN to open",
    font=("Arial", 13),
    fg="#6b7280",
    bg="white"
)
desc1.place(x=120, y=155)

# ================= PIN LABEL =================
pin_label = Label(
    card,
    text="Enter PIN",
    font=("Arial", 12, "bold"),
    fg="#111827",
    bg="white"
)
pin_label.place(x=35, y=195)

# ================= PIN FRAME =================
pin_frame = Frame(
    card,
    bg="white",
    highlightbackground="#d1d5db",
    highlightthickness=2
)
pin_frame.place(x=35, y=225, width=330, height=48)

# ================= PIN ENTRY =================
pin_entry = Entry(
    pin_frame,
    font=("Arial", 14),
    bd=0,
    fg="#374151",
    show="•"
)
pin_entry.place(x=15, y=11, width=240)

# ================= PLACEHOLDER =================
pin_entry.insert(0, "Enter your PIN")
pin_entry.config(fg="#9ca3af", show="")

def on_click(event):
    if pin_entry.get() == "Enter your PIN":
        pin_entry.delete(0, END)
        pin_entry.config(fg="#374151")
        if not show_password:
            pin_entry.config(show="•")

def on_leave(event):
    if pin_entry.get() == "":
        pin_entry.insert(0, "Enter your PIN")
        pin_entry.config(fg="#9ca3af", show="")

pin_entry.bind("<FocusIn>", on_click)
pin_entry.bind("<FocusOut>", on_leave)

# ================= EYE BUTTON =================
eye_btn = Button(
    pin_frame,
    text="👁",
    font=("Arial", 13),
    bd=0,
    bg="white",
    activebackground="white",
    cursor="hand2",
    command=toggle_password
)
eye_btn.place(x=285, y=5)

# ================= ENTER BUTTON =================
enter_btn = Button(
    card,
    text="ENTER",
    font=("Arial", 17, "bold"),
    fg="white",
    bg="#ff7900",
    activebackground="#e56d00",
    activeforeground="white",
    bd=0,
    cursor="hand2",
    command=enter_system
)
enter_btn.place(x=35, y=295, width=330, height=48)
def delete_product(index):

    global products

    confirm = messagebox.askyesno(
        "Delete Product",
        "Are you sure you want to delete this product?"
    )

    if confirm:

        products.pop(index)

        with open("products.json", "w") as file:
            json.dump(products, file)

        messagebox.showinfo(
            "Deleted",
            "Product deleted successfully!"
        )

        open_dashboard()
def display_products():

    # CLEAR OLD ROWS
    for widget in table_frame.winfo_children():

        if isinstance(widget, Frame):
            widget.destroy()

    y_position = 55

    search_text = search_var.get().strip().lower()

    for index, product in enumerate(products):

        # SEARCH FILTER
        if search_text != "" and search_text != "search products...":

            if search_text not in product[0].lower():
                continue

        # PRODUCT ROW
        row = Frame(
            table_frame,
            bg="#FAFAFA",
            highlightbackground="#E5E7EB",
            highlightthickness=1
        )

        row.place(
            x=10,
            y=y_position,
            width=940,
            height=50
        )

        Label(
            row,
            text=product[0],
            bg="#FAFAFA",
            fg="black",
            font=("Segoe UI", 11)
        ).place(x=20, y=15)

        Label(
            row,
            text=product[1],
            bg="#FAFAFA",
            fg="black",
            font=("Segoe UI", 11)
        ).place(x=360, y=15)

        Label(
            row,
            text=product[2],
            bg="#FAFAFA",
            fg="black",
            font=("Segoe UI", 11)
        ).place(x=530, y=15)

        if product[3] == "Good Stock":
            alert_bg = "#D1FAE5"
            alert_fg = "#065F46"

        elif product[3] == "Low Stock":
            alert_bg = "#FEF3C7"
            alert_fg = "#92400E"

        else:
            alert_bg = "#FECACA"
            alert_fg = "#991B1B"

        Label(
            row,
            text=product[3],
            bg=alert_bg,
            fg=alert_fg,
            font=("Segoe UI", 9, "bold"),
            padx=10,
            pady=3
        ).place(x=660, y=12)

        Button(
            row,
            text="Edit",
            bg="#3B82F6",
            fg="white",
            bd=0,
            command=lambda i=index: open_edit_product(i)
        ).place(x=780, y=10, width=60, height=30)

        Button(
            row,
            text="Delete",
            bg="#EF4444",
            fg="white",
            bd=0,
            command=lambda i=index: delete_product(i)
        ).place(x=850, y=10, width=70, height=30)

        y_position += 65
def save_report(action):

    global reports

    now = datetime.now()

    report_data = {
        "action": action,
        "date": now.strftime("%Y-%m-%d"),
        "month": now.strftime("%B"),
        "year": now.strftime("%Y")
    }

    reports.append(report_data)

    with open("reports.json", "w") as file:
        json.dump(reports, file)

# =====================================================
# DASHBOARD FUNCTION
# =====================================================

def open_dashboard():

    global sidebar_visible

    # CLEAR WINDOW
    for widget in root.winfo_children():
        widget.destroy()

    root.configure(bg="#ECECEC")

    sidebar_visible = True

    # =====================================================
    # LOAD LOGO
    # =====================================================

    logo_img = PhotoImage(file="logo(2)-cropforme.com.png")

    # Resize logo
    header_logo = logo_img.subsample(7, 7)

    # =====================================================
    # TOP HEADER
    # =====================================================

    top_header = Frame(
        root,
        bg="#F15A0A",
        height=135
    )

    top_header.pack(fill=X)
    # KEEP IMAGE
    top_header.logo = header_logo
    # =====================================================
    # HEADER CIRCLE
    # =====================================================

    logo_canvas = Canvas(
        top_header,
        width=110,
        height=110,
        bg="#F15A0A",
        highlightthickness=0
    )

    logo_canvas.place(x=145, y=12)

    # WHITE CIRCLE
    logo_canvas.create_oval(
        5, 5, 105, 105,
        fill="white",
        outline="white"
    )

    # PUT LOGO IMAGE
    logo_canvas.create_image(
        55, 55,
        image=header_logo
    )

    # =====================================================
    # HEADER TITLE
    # =====================================================

    title_label = Label(
        top_header,
        text="SCHOOL SUPPLIES INVENTORY SYSTEM",
        font=("Arial", 35, "bold"),
        fg="white",
        bg="#F15A0A"
    )

    title_label.place(x=285, y=40)

    # =====================================================
    # MAIN BODY
    # =====================================================

    body = Frame(root, bg="#ECECEC")
    body.pack(fill=BOTH, expand=True)

    # =====================================================
    # CONTENT
    # =====================================================

    content = Frame(body, bg="#ECECEC")
    content.pack(side=LEFT, fill=BOTH, expand=True)

    # =====================================================
    # SIDEBAR
    # =====================================================

    sidebar = Frame(
        body,
        bg="white",
        width=220
    )

    sidebar.pack(side=LEFT, fill=Y, before=content)

    # =====================================================
    # TOGGLE FUNCTION
    # =====================================================

    def toggle_sidebar():

        global sidebar_visible

        if sidebar_visible:

            sidebar.pack_forget()
            sidebar_visible = False

        else:

            sidebar.pack(
                side=LEFT,
                fill=Y,
                before=content
            )

            sidebar_visible = True

        hamburger_btn.lift()

    # =====================================================
    # HAMBURGER BUTTON
    # =====================================================

    hamburger_btn = Button(
        content,
        text="☰",
        bg="#ECECEC",
        fg="#F15A0A",
        bd=0,
        font=("Arial", 22, "bold"),
        cursor="hand2",
        command=toggle_sidebar
    )

    hamburger_btn.place(x=10, y=10)

    # =====================================================
    # SIDEBAR BUTTONS
    # =====================================================

    Button(
        sidebar,
        text="🏠 Dashboard",
        bg="#FFF5F0",
        fg="#F15A0A",
        bd=0,
        anchor="w",
        font=("Segoe UI", 12, "bold"),
        cursor="hand2"
    ).place(x=0, y=80, width=220, height=50)

    Button(
        sidebar,
        text="📊 Reports",
        bg="white",
        fg="black",
        bd=0,
        anchor="w",
        font=("Segoe UI", 12),
        cursor="hand2",
        command=open_reports
    ).place(x=0, y=140, width=220, height=50)

    # =====================================================
    # DASHBOARD TITLE
    # =====================================================

    Label(
        content,
        text="📦 Manage Product",
        bg="#ECECEC",
        fg="#F15A0A",
        font=("Segoe UI", 22, "bold")
    ).place(x=70, y=15)

    # =====================================================
    # MAIN CARD
    # =====================================================

    main_card = Frame(
        content,
        bg="white",
        highlightbackground="#DDDDDD",
        highlightthickness=1
    )

    main_card.place(x=30, y=70, width=1050, height=580)

    # ================= SEARCH BAR =================

    search_var = StringVar(value="")

    search_frame = Frame(
        main_card,
        bg="white",
        highlightbackground="#E5E7EB",
        highlightthickness=1
    )

    search_frame.place(x=30, y=30, width=330, height=42)

    Label(
        search_frame,
        text="🔍",
        bg="white",
        fg="gray",
        font=("Segoe UI Emoji", 12)
    ).place(x=10, y=8)

    search_entry = Entry(
        search_frame,
        textvariable=search_var,
        bd=0,
        font=("Segoe UI", 11),
        fg="gray"
    )

    search_entry.place(x=40, y=10, width=250)

    search_entry.insert(0, "Search products...")

    # ================= SEARCH PLACEHOLDER =================

    def clear_search(event):

        if search_entry.get() == "Search products...":
            search_entry.delete(0, END)
            search_entry.config(fg="black")

    def restore_search(event):

        if search_entry.get() == "":
            search_entry.insert(0, "Search products...")
            search_entry.config(fg="gray")

    search_entry.bind("<FocusIn>", clear_search)
    search_entry.bind("<FocusOut>", restore_search)

    # =====================================================
    # ADD PRODUCT BUTTON
    # =====================================================

    Button(
        main_card,
        text="+ Add Product",
        bg="#F15A0A",
        fg="white",
        activebackground="#D94E07",
        activeforeground="white",
        font=("Segoe UI", 12, "bold"),
        bd=0,
        cursor="hand2",
        command=open_add_product
    ).place(x=820, y=30, width=180, height=40)

    # =====================================================
    # TABLE AREA
    # =====================================================

    table_frame = Frame(
        main_card,
        bg="white",
        highlightbackground="#E5E5E5",
        highlightthickness=1
    )

    table_frame.place(x=30, y=100, width=970, height=400)

    # =====================================================
    # TABLE HEADERS
    # =====================================================

    headers = [
        "Product Name",
        "Price (PHP)",
        "Quantity",
        "Alert",
        "Actions"
    ]

    positions = [30, 350, 520, 680, 840]

    for i in range(len(headers)):

        Label(
            table_frame,
            text=headers[i],
            bg="white",
            fg="#F15A0A",
            font=("Segoe UI", 11, "bold")
        ).place(x=positions[i], y=15)

    for i in range(len(headers)):
        Label(
            table_frame,
            text=headers[i],
            bg="white",
            fg="#F15A0A",
            font=("Segoe UI", 11, "bold")
        ).place(x=positions[i], y=15)
    # =====================================================
    # TABLE AREA
    # =====================================================

    table_frame = Frame(
        main_card,
        bg="white",
        highlightbackground="#E5E5E5",
        highlightthickness=1
    )

    # FIXED HEIGHT
    table_frame.place(x=30, y=100, width=970, height=400)

    # =====================================================
    # TABLE HEADERS
    # =====================================================

    headers = [
        "Product Name",
        "Price (PHP)",
        "Quantity",
        "Alert",
        "Actions"
    ]

    positions = [30, 350, 520, 680, 840]

    for i in range(len(headers)):
        Label(
            table_frame,
            text=headers[i],
            bg="white",
            fg="#F15A0A",
            font=("Segoe UI", 11, "bold")
        ).place(x=positions[i], y=15)


    # =====================================================
    # DISPLAY PRODUCTS FUNCTION
    # =====================================================

    def display_products():

        # REMOVE OLD PRODUCT ROWS ONLY
        for widget in table_frame.winfo_children():

            if str(widget.winfo_class()) == "Frame":
                widget.destroy()

        y_position = 55

        search_text = search_var.get().strip().lower()

        for index, product in enumerate(products):

            # SEARCH FILTER
            if (
                    search_text != "" and
                    search_text != "search products..."
            ):

                if search_text not in product[0].lower():
                    continue

            # =================================================
            # PRODUCT ROW
            # =================================================

            row = Frame(
                table_frame,
                bg="#FAFAFA",
                highlightbackground="#E5E7EB",
                highlightthickness=1
            )

            row.place(
                x=10,
                y=y_position,
                width=940,
                height=50
            )

            # PRODUCT NAME
            Label(
                row,
                text=product[0],
                bg="#FAFAFA",
                fg="black",
                font=("Segoe UI", 11)
            ).place(x=20, y=15)

            # PRICE
            Label(
                row,
                text=product[1],
                bg="#FAFAFA",
                fg="black",
                font=("Segoe UI", 11)
            ).place(x=360, y=15)

            # QUANTITY
            Label(
                row,
                text=product[2],
                bg="#FAFAFA",
                fg="black",
                font=("Segoe UI", 11)
            ).place(x=530, y=15)

            # =================================================
            # ALERT COLOR
            # =================================================

            if product[3] == "Good Stock":

                alert_bg = "#D1FAE5"
                alert_fg = "#065F46"

            elif product[3] == "Low Stock":

                alert_bg = "#FEF3C7"
                alert_fg = "#92400E"

            else:

                alert_bg = "#FECACA"
                alert_fg = "#991B1B"

            # ALERT LABEL
            Label(
                row,
                text=product[3],
                bg=alert_bg,
                fg=alert_fg,
                font=("Segoe UI", 9, "bold"),
                padx=10,
                pady=3
            ).place(x=660, y=12)

            # EDIT BUTTON
            Button(
                row,
                text="Edit",
                bg="#3B82F6",
                fg="white",
                bd=0,
                font=("Segoe UI", 9, "bold"),
                cursor="hand2",
                command=lambda i=index: open_edit_product(i)
            ).place(x=780, y=10, width=60, height=30)

            # DELETE BUTTON
            Button(
                row,
                text="Delete",
                bg="#EF4444",
                fg="white",
                bd=0,
                font=("Segoe UI", 9, "bold"),
                cursor="hand2",
                command=lambda i=index: delete_product(i)
            ).place(x=850, y=10, width=70, height=30)

            y_position += 65

    # =====================================================
    # STEP 4 - LIVE SEARCH
    # =====================================================

    def search_products(*args):
        display_products()

    search_var.trace_add("write", search_products)

    # FIRST DISPLAY
    display_products()
    # =====================================================
    # TOTAL INVENTORY COMPUTATION
    # =====================================================

    total_inventory = 0

    for product in products:

        try:
            price = float(
                product[1]
                .replace("₱", "")
                .replace(",", "")
            )

            quantity = int(product[2])

            total_inventory += price * quantity

        except:
            pass

    # =====================================================
    # INVENTORY SUMMARY CARD
    # =====================================================

    summary_frame = Frame(
        main_card,
        bg="#FFF7ED",
        highlightbackground="#FDBA74",
        highlightthickness=1
    )

    summary_frame.place(
        x=30,
        y=520,
        width=970,
        height=50
    )

    Label(
        summary_frame,
        text="Total Inventory Value",
        bg="#FFF7ED",
        fg="#9A3412",
        font=("Segoe UI", 12, "bold")
    ).place(x=20, y=13)

    Label(
        summary_frame,
        text=f"₱{total_inventory:,.2f}",
        bg="#FFF7ED",
        fg="#F15A0A",
        font=("Segoe UI", 13, "bold")
    ).place(x=700, y=12)
# =========================================================
# ADD PRODUCT WINDOW
# =========================================================

def open_add_product():

    global products

    # ================= CLEAR WINDOW =================
    for widget in root.winfo_children():
        widget.destroy()

    root.configure(bg="#ECECEC")

    sidebar_visible = True

    # =====================================================
    # LOAD LOGO
    # =====================================================

    logo_img = PhotoImage(file="logo(2)-cropforme.com.png")
    header_logo = logo_img.subsample(9, 9)

    # =====================================================
    # TOP HEADER
    # =====================================================

    top_header = Frame(
        root,
        bg="#F15A0A",
        height=135
    )

    top_header.pack(fill=X)
    # KEEP IMAGE
    top_header.logo = header_logo
    # ================= HEADER CIRCLE =================

    logo_canvas = Canvas(
        top_header,
        width=110,
        height=110,
        bg="#F15A0A",
        highlightthickness=0
    )

    logo_canvas.place(x=145, y=12)

    logo_canvas.create_oval(
        5, 5, 105, 105,
        fill="white",
        outline="white"
    )

    logo_canvas.create_image(
        55, 55,
        image=header_logo
    )

    # ================= HEADER TITLE =================

    Label(
        top_header,
        text="SCHOOL SUPPLIES INVENTORY SYSTEM",
        font=("Arial", 35, "bold"),
        fg="white",
        bg="#F15A0A"
    ).place(x=285, y=40)

    # =====================================================
    # MAIN BODY
    # =====================================================

    body = Frame(root, bg="#ECECEC")
    body.pack(fill=BOTH, expand=True)

    # =====================================================
    # CONTENT
    # =====================================================

    content = Frame(body, bg="#ECECEC")
    content.pack(side=LEFT, fill=BOTH, expand=True)

    # =====================================================
    # SIDEBAR
    # =====================================================

    sidebar = Frame(
        body,
        bg="white",
        width=220
    )

    sidebar.pack(side=LEFT, fill=Y, before=content)
    sidebar.pack_propagate(False)

    # =====================================================
    # TOGGLE SIDEBAR
    # =====================================================

    def toggle_sidebar():

        nonlocal sidebar_visible

        if sidebar_visible:

            sidebar.pack_forget()
            sidebar_visible = False

        else:

            sidebar.pack(
                side=LEFT,
                fill=Y,
                before=content
            )

            sidebar_visible = True

        hamburger_btn.lift()

    # =====================================================
    # HAMBURGER BUTTON
    # =====================================================

    hamburger_btn = Button(
        content,
        text="☰",
        bg="#ECECEC",
        fg="#F15A0A",
        bd=0,
        font=("Arial", 22, "bold"),
        cursor="hand2",
        command=toggle_sidebar
    )

    hamburger_btn.place(x=10, y=10)

    # =====================================================
    # SIDEBAR BUTTONS
    # =====================================================

    Button(
        sidebar,
        text="🏠 Dashboard",
        bg="#FFF5F0",
        fg="#F15A0A",
        bd=0,
        anchor="w",
        font=("Segoe UI", 12, "bold"),
        cursor="hand2",
        command=open_dashboard
    ).place(x=0, y=80, width=220, height=50)

    Button(
        sidebar,
        text="📊 Reports",
        bg="white",
        fg="black",
        bd=0,
        anchor="w",
        font=("Segoe UI", 12),
        cursor="hand2",
        command=open_reports
    ).place(x=0, y=140, width=220, height=50)

    # =====================================================
    # PAGE TITLE
    # =====================================================

    Label(
        content,
        text="📦 Add Product",
        bg="#ECECEC",
        fg="#F15A0A",
        font=("Segoe UI", 22, "bold")
    ).place(x=70, y=15)

    # =====================================================
    # MAIN CARD
    # =====================================================

    card = Frame(
        content,
        bg="white",
        highlightbackground="#DDDDDD",
        highlightthickness=1
    )

    card.place(
        relx=0.5,
        rely=0.52,
        anchor=CENTER,
        width=850,
        height=460
    )

    # =====================================================
    # PRODUCT NAME
    # =====================================================

    Label(
        card,
        text="Product Name",
        bg="white",
        fg="black",
        font=("Segoe UI", 12, "bold")
    ).place(x=40, y=40)

    product_name = Entry(
        card,
        font=("Segoe UI", 12),
        bd=1,
        relief="solid"
    )

    product_name.place(x=40, y=75, width=760, height=45)

    # =====================================================
    # PRICE
    # =====================================================

    Label(
        card,
        text="Price",
        bg="white",
        fg="black",
        font=("Segoe UI", 12, "bold")
    ).place(x=40, y=145)

    price_entry = Entry(
        card,
        font=("Segoe UI", 12),
        bd=1,
        relief="solid"
    )

    price_entry.place(x=40, y=180, width=760, height=45)

    # =====================================================
    # QUANTITY
    # =====================================================

    Label(
        card,
        text="Quantity",
        bg="white",
        fg="black",
        font=("Segoe UI", 12, "bold")
    ).place(x=40, y=250)

    quantity_entry = Entry(
        card,
        font=("Segoe UI", 12),
        bd=1,
        relief="solid"
    )

    quantity_entry.place(x=40, y=285, width=760, height=45)

    # =====================================================
    # SAVE PRODUCT FUNCTION
    # =====================================================

    def save_product():

        global products

        name = product_name.get().title().strip()
        price = price_entry.get().strip()
        quantity = quantity_entry.get().strip()

        if (
                name == "" or
                price == "" or
                quantity == ""
        ):
            messagebox.showerror(
                "Error",
                "Please fill all fields."
            )

            return

        # CHECK IF QUANTITY IS NUMBER
        if not quantity.isdigit():
            messagebox.showerror(
                "Error",
                "Quantity must be a number."
            )

            return

        # AUTO ALERT STATUS
        qty = int(quantity)

        if qty <= 10:
            alert = "Critical"

        elif qty <= 50:
            alert = "Low Stock"

        else:
            alert = "Good Stock"

        # SAVE PRODUCT
        products.append([
            name,
            "₱" + price,
            quantity,
            alert
        ])

        # SAVE TO JSON FILE
        with open("products.json", "w") as file:
            json.dump(products, file)

        # SAVE TO JSON FILE
        with open("products.json", "w") as file:
            json.dump(products, file)

        save_report(
            f"Added product: {name} | Price: ₱{price} | Quantity: {quantity}"
        )

        messagebox.showinfo(
            "Success",
            "Product added successfully!"
        )

        open_dashboard()
    # =====================================================
    # CANCEL BUTTON
    # =====================================================

    Button(
        card,
        text="Cancel",
        bg="white",
        fg="#F15A0A",
        activebackground="white",
        activeforeground="#F15A0A",
        font=("Segoe UI", 12, "bold"),
        bd=2,
        relief="solid",
        cursor="hand2",
        command=open_dashboard
    ).place(x=430, y=375, width=160, height=45)

    # =====================================================
    # SAVE BUTTON
    # =====================================================

    Button(
        card,
        text="💾 Save Product",
        bg="#F15A0A",
        fg="white",
        activebackground="#D94E07",
        activeforeground="white",
        font=("Segoe UI", 12, "bold"),
        bd=0,
        cursor="hand2",
        command=save_product
    ).place(x=610, y=375, width=190, height=45)

# =========================================================
# EDIT PRODUCT WINDOW
# =========================================================

def open_edit_product(index):

    global products

    # ================= CLEAR WINDOW =================
    for widget in root.winfo_children():
        widget.destroy()

    root.configure(bg="#ECECEC")

    sidebar_visible = True

    # =====================================================
    # LOAD LOGO
    # =====================================================

    logo_img = PhotoImage(file="logo(2)-cropforme.com.png")
    header_logo = logo_img.subsample(9, 9)

    # =====================================================
    # TOP HEADER
    # =====================================================

    top_header = Frame(
        root,
        bg="#F15A0A",
        height=135
    )

    top_header.pack(fill=X)
    # KEEP IMAGE
    top_header.logo = header_logo
    # ================= HEADER CIRCLE =================

    logo_canvas = Canvas(
        top_header,
        width=110,
        height=110,
        bg="#F15A0A",
        highlightthickness=0
    )

    logo_canvas.place(x=145, y=12)

    logo_canvas.create_oval(
        5, 5, 105, 105,
        fill="white",
        outline="white"
    )

    logo_canvas.create_image(
        55, 55,
        image=header_logo
    )

    # ================= HEADER TITLE =================

    Label(
        top_header,
        text="SCHOOL SUPPLIES INVENTORY SYSTEM",
        font=("Arial", 35, "bold"),
        fg="white",
        bg="#F15A0A"
    ).place(x=285, y=40)

    # =====================================================
    # MAIN BODY
    # =====================================================

    body = Frame(root, bg="#ECECEC")
    body.pack(fill=BOTH, expand=True)

    # =====================================================
    # CONTENT
    # =====================================================

    content = Frame(body, bg="#ECECEC")
    content.pack(side=LEFT, fill=BOTH, expand=True)

    # =====================================================
    # SIDEBAR
    # =====================================================

    sidebar = Frame(
        body,
        bg="white",
        width=220
    )

    sidebar.pack(side=LEFT, fill=Y, before=content)
    sidebar.pack_propagate(False)

    # =====================================================
    # TOGGLE SIDEBAR
    # =====================================================

    def toggle_sidebar():

        nonlocal sidebar_visible

        if sidebar_visible:

            sidebar.pack_forget()
            sidebar_visible = False

        else:

            sidebar.pack(
                side=LEFT,
                fill=Y,
                before=content
            )

            sidebar_visible = True

        hamburger_btn.lift()

    # =====================================================
    # HAMBURGER BUTTON
    # =====================================================

    hamburger_btn = Button(
        content,
        text="☰",
        bg="#ECECEC",
        fg="#F15A0A",
        bd=0,
        font=("Arial", 22, "bold"),
        cursor="hand2",
        command=toggle_sidebar
    )

    hamburger_btn.place(x=10, y=10)

    # =====================================================
    # SIDEBAR BUTTONS
    # =====================================================

    Button(
        sidebar,
        text="🏠 Dashboard",
        bg="#FFF5F0",
        fg="#F15A0A",
        bd=0,
        anchor="w",
        font=("Segoe UI", 12, "bold"),
        cursor="hand2",
        command=open_dashboard
    ).place(x=0, y=80, width=220, height=50)

    Button(
        sidebar,
        text="📊 Reports",
        bg="white",
        fg="black",
        bd=0,
        anchor="w",
        font=("Segoe UI", 12),
        cursor="hand2",
        command=open_reports
    ).place(x=0, y=140, width=220, height=50)
    # =====================================================
    # PAGE TITLE
    # =====================================================

    Label(
        content,
        text="✏ Update Product",
        bg="#ECECEC",
        fg="#F15A0A",
        font=("Segoe UI", 22, "bold")
    ).place(x=70, y=15)

    # =====================================================
    # MAIN CARD
    # =====================================================

    card = Frame(
        content,
        bg="white",
        highlightbackground="#DDDDDD",
        highlightthickness=1
    )

    card.place(
        relx=0.5,
        rely=0.52,
        anchor=CENTER,
        width=850,
        height=460
    )

    # =====================================================
    # PRODUCT NAME
    # =====================================================

    Label(
        card,
        text="Product Name",
        bg="white",
        fg="black",
        font=("Segoe UI", 12, "bold")
    ).place(x=40, y=40)

    product_name = Entry(
        card,
        font=("Segoe UI", 12),
        bd=1,
        relief="solid"
    )

    product_name.place(x=40, y=75, width=760, height=45)

    product_name.insert(0, products[index][0])

    # =====================================================
    # PRICE
    # =====================================================

    Label(
        card,
        text="Price",
        bg="white",
        fg="black",
        font=("Segoe UI", 12, "bold")
    ).place(x=40, y=145)

    price_entry = Entry(
        card,
        font=("Segoe UI", 12),
        bd=1,
        relief="solid"
    )

    price_entry.place(x=40, y=180, width=760, height=45)

    price_entry.insert(0, products[index][1].replace("₱", ""))

    # =====================================================
    # QUANTITY
    # =====================================================

    Label(
        card,
        text="Quantity",
        bg="white",
        fg="black",
        font=("Segoe UI", 12, "bold")
    ).place(x=40, y=250)

    quantity_entry = Entry(
        card,
        font=("Segoe UI", 12),
        bd=1,
        relief="solid"
    )

    quantity_entry.place(x=40, y=285, width=760, height=45)

    quantity_entry.insert(0, products[index][2])

    # =====================================================
    # UPDATE PRODUCT FUNCTION
    # =====================================================

    def update_product():

        global products

        name = product_name.get().title().strip()
        price = price_entry.get().strip()
        quantity = quantity_entry.get().strip()

        if (
                name == "" or
                price == "" or
                quantity == ""
        ):

            messagebox.showerror(
                "Error",
                "Please fill all fields."
            )

            return

        # CHECK IF QUANTITY IS NUMBER
        if not quantity.isdigit():

            messagebox.showerror(
                "Error",
                "Quantity must be a number."
            )

            return

        qty = int(quantity)

        # AUTO ALERT STATUS
        if qty <= 10:
            alert = "Critical"

        elif qty <= 50:
            alert = "Low Stock"

        else:
            alert = "Good Stock"

        # UPDATE PRODUCT
        products[index] = [
            name,
            "₱" + price,
            quantity,
            alert
        ]

        # SAVE TO JSON
        with open("products.json", "w") as file:
            json.dump(products, file)

        with open("products.json", "w") as file:
            json.dump(products, file)

        save_report(
            f"Updated product: {name} | New Quantity: {quantity}"
        )

        messagebox.showinfo(
            "Success",
            "Product updated successfully!"
        )

        open_dashboard()

    # =====================================================
    # CANCEL BUTTON
    # =====================================================

    Button(
        card,
        text="Cancel",
        bg="white",
        fg="#F15A0A",
        activebackground="white",
        activeforeground="#F15A0A",
        font=("Segoe UI", 12, "bold"),
        bd=2,
        relief="solid",
        cursor="hand2",
        command=open_dashboard
    ).place(x=430, y=375, width=160, height=45)

    # =====================================================
    # SAVE BUTTON
    # =====================================================

    Button(
        card,
        text="💾 Save",
        bg="#F15A0A",
        fg="white",
        activebackground="#D94E07",
        activeforeground="white",
        font=("Segoe UI", 12, "bold"),
        bd=0,
        cursor="hand2",
        command=update_product
    ).place(x=610, y=375, width=190, height=45)

    # =========================================================
    # DELETE PRODUCT FUNCTION
    # =========================================================

def delete_product(index):

    global products

    confirm = messagebox.askyesno(
        "Delete Product",
        "Are you sure you want to delete this product?"
    )

    if confirm:
        # REMOVE PRODUCT
        deleted_name = products[index][0]

        products.pop(index)

        with open("products.json", "w") as file:
            json.dump(products, file)

        save_report(
            f"Deleted product: {deleted_name}"
        )

        # SAVE UPDATED PRODUCTS
        with open("products.json", "w") as file:
            json.dump(products, file)

        messagebox.showinfo(
            "Deleted",
            "Product deleted successfully!"
        )

        # REFRESH DASHBOARD
        open_dashboard()
# =====================================================
# REPORTS PAGE
# =====================================================

def open_reports():

    global reports

    # ================= CLEAR WINDOW =================
    for widget in root.winfo_children():
        widget.destroy()

    root.configure(bg="#ECECEC")

    sidebar_visible = True

    # =====================================================
    # LOAD LOGO
    # =====================================================

    logo_img = PhotoImage(file="logo(2)-cropforme.com.png")
    header_logo = logo_img.subsample(7, 7)

    # =====================================================
    # TOP HEADER
    # =====================================================

    top_header = Frame(
        root,
        bg="#F15A0A",
        height=135
    )

    top_header.pack(fill=X)

    top_header.logo = header_logo

    # ================= HEADER CIRCLE =================

    logo_canvas = Canvas(
        top_header,
        width=110,
        height=110,
        bg="#F15A0A",
        highlightthickness=0
    )

    logo_canvas.place(x=145, y=12)

    logo_canvas.create_oval(
        5, 5, 105, 105,
        fill="white",
        outline="white"
    )

    logo_canvas.create_image(
        55, 55,
        image=header_logo
    )

    # ================= HEADER TITLE =================

    Label(
        top_header,
        text="SCHOOL SUPPLIES INVENTORY SYSTEM",
        font=("Arial", 35, "bold"),
        fg="white",
        bg="#F15A0A"
    ).place(x=285, y=40)

    # =====================================================
    # MAIN BODY
    # =====================================================

    body = Frame(root, bg="#ECECEC")
    body.pack(fill=BOTH, expand=True)

    # =====================================================
    # CONTENT
    # =====================================================

    content = Frame(body, bg="#ECECEC")
    content.pack(side=LEFT, fill=BOTH, expand=True)

    # =====================================================
    # SIDEBAR
    # =====================================================

    sidebar = Frame(
        body,
        bg="white",
        width=220
    )

    sidebar.pack(side=LEFT, fill=Y, before=content)
    sidebar.pack_propagate(False)

    # =====================================================
    # TOGGLE SIDEBAR
    # =====================================================

    def toggle_sidebar():

        nonlocal sidebar_visible

        if sidebar_visible:

            sidebar.pack_forget()
            sidebar_visible = False

        else:

            sidebar.pack(
                side=LEFT,
                fill=Y,
                before=content
            )

            sidebar_visible = True

        hamburger_btn.lift()

    # =====================================================
    # HAMBURGER BUTTON
    # =====================================================

    hamburger_btn = Button(
        content,
        text="☰",
        bg="#ECECEC",
        fg="#F15A0A",
        bd=0,
        font=("Arial", 22, "bold"),
        cursor="hand2",
        command=toggle_sidebar
    )

    hamburger_btn.place(x=10, y=10)

    # =====================================================
    # SIDEBAR BUTTONS
    # =====================================================

    Button(
        sidebar,
        text="🏠 Dashboard",
        bg="white",
        fg="black",
        bd=0,
        anchor="w",
        font=("Segoe UI", 12),
        cursor="hand2",
        command=open_dashboard
    ).place(x=0, y=80, width=220, height=50)

    Button(
        sidebar,
        text="📊 Reports",
        bg="#FFF5F0",
        fg="#F15A0A",
        bd=0,
        anchor="w",
        font=("Segoe UI", 12, "bold"),
        cursor="hand2"
    ).place(x=0, y=140, width=220, height=50)

    # =====================================================
    # PAGE TITLE
    # =====================================================

    Label(
        content,
        text="📊 All Reports",
        bg="#ECECEC",
        fg="#F15A0A",
        font=("Segoe UI", 22, "bold")
    ).place(x=70, y=15)

    # ================= MAIN CARD =================

    card = Frame(
        content,
        bg="white",
        width=970,
        height=480
    )

    card.place(
        relx=0.5,
        rely=0.55,
        anchor=CENTER
    )

    card.config(
        highlightbackground="#DDDDDD",
        highlightthickness=1
    )

    # =====================================================
    # YEAR DROPDOWN
    # =====================================================

    year_var = StringVar()
    year_var.set("Year")

    year_menu = OptionMenu(
        content,
        year_var,
        "Year",
        "2026",
        "2025",
        "2024",
        "2023"
    )

    year_menu.config(
        bg="white",
        fg="black",
        font=("Segoe UI", 10),
        bd=0
    )

    year_menu.place(x=620, y=25, width=110, height=35)

    # =====================================================
    # MONTH DROPDOWN
    # =====================================================

    month_var = StringVar()
    month_var.set("Month")

    month_menu = OptionMenu(
        content,
        month_var,
        "Month",
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December"
    )

    month_menu.config(
        bg="white",
        fg="black",
        font=("Segoe UI", 10),
        bd=0
    )

    month_menu.place(x=740, y=25, width=110, height=35)

    # =====================================================
    # DATE DROPDOWN
    # =====================================================

    date_var = StringVar()
    date_var.set("Date")

    date_menu = OptionMenu(
        content,
        date_var,
        "Date",
        "01", "02", "03", "04", "05",
        "06", "07", "08", "09", "10",
        "11", "12", "13", "14", "15",
        "16", "17", "18", "19", "20",
        "21", "22", "23", "24", "25",
        "26", "27", "28", "29", "30",
        "31"
    )

    date_menu.config(
        bg="white",
        fg="black",
        font=("Segoe UI", 10),
        bd=0
    )

    date_menu.place(x=860, y=25, width=110, height=35)

    # =====================================================
    # REPORTS FRAME
    # =====================================================

    reports_frame = Frame(
        card,
        bg="white"
    )

    reports_frame.place(
        x=20,
        y=80,
        width=930,
        height=370
    )

    # =====================================================
    # DISPLAY REPORTS FUNCTION
    # =====================================================

    def display_reports(*args):

        # CLEAR OLD REPORTS
        for widget in reports_frame.winfo_children():
            widget.destroy()

        selected_year = year_var.get()
        selected_month = month_var.get()
        selected_date = date_var.get()

        filtered_reports = []

        for report in reports:

            show = True

            # YEAR FILTER
            if selected_year != "Year":

                if report["year"] != selected_year:
                    show = False

            # MONTH FILTER
            if selected_month != "Month":

                if report["month"] != selected_month:
                    show = False

            # DATE FILTER
            if selected_date != "Date":

                report_day = report["date"].split("-")[2]

                if report_day != selected_date:
                    show = False

            if show:
                filtered_reports.append(report)

        # =====================================================
        # DISPLAY REPORTS
        # =====================================================

        y_position = 10

        # IF NO REPORTS
        if len(filtered_reports) == 0:

            Label(
                reports_frame,
                text="No reports found.",
                bg="white",
                fg="gray",
                font=("Segoe UI", 13)
            ).place(x=330, y=150)

            return

        # SHOW LATEST FIRST
        for report in reversed(filtered_reports):

            report_box = Frame(
                reports_frame,
                bg="#FAFAFA",
                highlightbackground="#E5E7EB",
                highlightthickness=1
            )

            report_box.place(
                x=10,
                y=y_position,
                width=890,
                height=55
            )

            Label(
                report_box,
                text=report["action"],
                bg="#FAFAFA",
                fg="black",
                font=("Segoe UI", 11, "bold")
            ).place(x=20, y=15)

            Label(
                report_box,
                text=report["date"],
                bg="#FAFAFA",
                fg="gray",
                font=("Segoe UI", 10)
            ).place(x=720, y=17)

            y_position += 70

    # =====================================================
    # AUTO REFRESH WHEN DROPDOWN CHANGES
    # =====================================================

    year_var.trace_add("write", display_reports)
    month_var.trace_add("write", display_reports)
    date_var.trace_add("write", display_reports)

    # FIRST DISPLAY
    display_reports()
# =====================================================
# RUN PROGRAM
# =====================================================

root.mainloop()