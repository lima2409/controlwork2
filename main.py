import flet as ft
from db import main_db


def main(page: ft.Page):
    page.title = "Список покупок"
    page.theme_mode = ft.ThemeMode.LIGHT

    item_list = ft.Column()
    filter_type = "all"

    def load_items():
        item_list.controls.clear()

        for item_id, item, purchased in main_db.get_items(filter_type):
            item_list.controls.append(
                view_item(item_id, item, purchased)
            )

        page.update()

    def view_item(item_id, item_text, purchased):

        checkbox = ft.Checkbox(
            value=bool(purchased),
            on_change=lambda e: toggle_item(item_id, e.control.value)
        )

        text = ft.Text(item_text, expand=True)

        delete_btn = ft.IconButton(
            icon=ft.Icons.DELETE,
            on_click=lambda e: delete_item(item_id)
        )

        return ft.Row([checkbox, text, delete_btn])

    def add_item(_):
        if input_field.value:
            main_db.add_item(input_field.value)
            input_field.value = ""
            load_items()

    def toggle_item(item_id, value):
        main_db.update_item(item_id, int(value))
        load_items()

    def delete_item(item_id):
        main_db.delete_item(item_id)
        load_items()

    def set_filter(value):
        nonlocal filter_type
        filter_type = value
        load_items()

    input_field = ft.TextField(
        expand=True,
        on_submit=add_item
    )

    add_button = ft.ElevatedButton(
    "ADD",
    on_click=add_item
    )

    filter_row = ft.Row([
        ft.ElevatedButton("Все", on_click=lambda e: set_filter("all")),
        ft.ElevatedButton("Купленные", on_click=lambda e: set_filter("purchased")),
        ft.ElevatedButton("Непокупленные", on_click=lambda e: set_filter("unpurchased")),
    ])

    page.add(
        ft.Row([input_field, add_button]),
        filter_row,
        item_list
    )

    load_items()


if __name__ == "__main__":
    main_db.init_db()
    ft.app(target=main)