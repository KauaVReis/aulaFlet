import flet as ft


def main(page: ft.Page):
    page.bgcolor = "orange"

    def mostrar_mensagem(e):
        page.add(ft.Text("Sua broca é a broca que perfurará os céus!"))

    page.add(
        ft.Text("Acredite no eu que acredita em você!"),
        ft.Image(src="images/kamina.jpg", height=350),
        ft.Button(content="SUPERAR O IMPOSSÍVEL!", on_click=mostrar_mensagem),
    )


ft.run(main)
