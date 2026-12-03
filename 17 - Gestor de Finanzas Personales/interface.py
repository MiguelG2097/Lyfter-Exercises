
import FreeSimpleGUI as sg
from persistence import save_data


def create_main_window(manager):
    headings = ["Title", "Amount", "Category", "Type"]

    layout = [
        [sg.Text("Personal Finance Manager", font=("Arial", 18))],
        [sg.Text("Financial Movements")],
        [
            sg.Table(
                values=manager.get_movements(),
                headings=headings,
                key="-TABLE-",
                auto_size_columns=False,
                col_widths=[25, 15, 20, 12],
                justification="left",
                num_rows=15
            )
        ],
        [
            sg.Button("Add Category"),
            sg.Button("Add Expense"),
            sg.Button("Add Income")
        ],
        [sg.Button("Exit")]
    ]

    window = sg.Window("Personal Finance Manager", layout)

    return window


def open_category_window(manager):
    layout = [
        [sg.Text("New Category", font=("Arial", 16))],
        [sg.Text("Category name:")],
        [sg.Input(key="-CATEGORY-")],
        [sg.Button("Save"), sg.Button("Cancel")]
    ]

    window = sg.Window("Add Category", layout, modal=True)

    while True:
        event, values = window.read()

        if event == sg.WIN_CLOSED or event == "Cancel":
            break

        if event == "Save":
            try:
                manager.add_category(values["-CATEGORY-"])

            except ValueError as error:
                sg.popup_error(str(error))

            else:
                save_data(manager)
                break

    window.close()


def open_movement_window(manager, movement_type):
    categories = manager.get_category_names()

    if len(categories) == 0:
        sg.popup_error(
            "No categories available.",
            "Please add a category first."
        )
        return

    layout = [
        [sg.Text("New " + movement_type, font=("Arial", 16))],
        [sg.Text("Title:", size=(10, 1)),
         sg.Input(key="-TITLE-")],
        [sg.Text("Amount:", size=(10, 1)),
         sg.Input(key="-AMOUNT-")],
        [sg.Text("Category:", size=(10, 1)),
         sg.Combo(
             categories,
             key="-CATEGORY-",
             readonly=True
         )],
        [sg.Button("Save"), sg.Button("Cancel")]
    ]

    window = sg.Window(
        "Add " + movement_type,
        layout,
        modal=True
    )

    while True:
        event, values = window.read()

        if event == sg.WIN_CLOSED or event == "Cancel":
            break

        if event == "Save":
            try:
                manager.add_movement(
                    values["-TITLE-"],
                    values["-AMOUNT-"],
                    values["-CATEGORY-"],
                    movement_type
                )

            except ValueError as error:
                sg.popup_error(str(error))

            else:
                save_data(manager)
                break

    window.close()


def run_interface(manager):
    sg.theme("LightBlue3")

    window = create_main_window(manager)

    while True:
        event, values = window.read()

        if event == sg.WIN_CLOSED or event == "Exit":
            save_data(manager)
            break

        if event == "Add Category":
            open_category_window(manager)

        elif event == "Add Expense":
            open_movement_window(manager, "Expense")

        elif event == "Add Income":
            open_movement_window(manager, "Income")

        window["-TABLE-"].update(
            values=manager.get_movements()
        )

    window.close()
