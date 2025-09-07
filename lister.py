from nicegui import ui

# List storage
mylist = []
ui.colors(primary="#800000")

# Main display column
with ui.row().classes('w-full h-fit'):
    ui.input()
    ui.button(icon='search')
card = ui.card().classes('w-full h-full')

# -----------------------------
# Utility Functions
# -----------------------------

def update_list_display():
    card.clear()
    with card:
        for item in mylist:
            ui.label(item)
ui.image("data:image/jpeg;base64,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")
# -----------------------------
# Add Item
# -----------------------------

def add():
    if a.value and a.value.strip():
        item = a.value.strip()
        mylist.append(item)
        update_list_display()
        ui.notify(f"Added: {item}")
    else:
        ui.notify("Cannot add empty item", type="warning")
    dopen.close()

# -----------------------------
# Remove Specific Item
# -----------------------------

def clear():
    if c.value in mylist:
        mylist.remove(c.value)
        ui.notify(f"Removed: {c.value}")
        update_list_display()
    else:
        ui.notify("Item not found", type="warning")
    copen.close()

def open_clear_dialog():
    if not mylist:
        ui.notify("List is already empty", type="warning")
        return
    c.options = mylist
    c.update()
    copen.open()

# -----------------------------
# Clear All Items
# -----------------------------

def clear_all():
    if mylist:
        mylist.clear()
        ui.notify("All items cleared")
    else:
        ui.notify("List is already empty", type="warning")
    update_list_display()

# -----------------------------
# Dialogs
# -----------------------------

with ui.dialog() as dopen, ui.card():
    a = ui.input(label="Enter item")
    ui.button('Append', on_click=add)

with ui.dialog() as copen, ui.card():
    c = ui.select(mylist, label="Select item to remove")
    ui.button('Remove', on_click=clear)

# -----------------------------
# Header & Controls
# -----------------------------

with ui.header().classes("bg-gradient-to-l from-red-300 to-red-950 items-center"):
    ui.label("Mr. Lister").classes("text-2xl font-bold")
    ui.space()
    ui.button(icon='add', on_click=dopen.open)
    ui.button(icon='remove', on_click=open_clear_dialog)
    ui.button(icon='dangerous', on_click=clear_all)

# -----------------------------
# Initial Display
# -----------------------------

update_list_display()

# -----------------------------
# Run App
# -----------------------------

ui.run()
