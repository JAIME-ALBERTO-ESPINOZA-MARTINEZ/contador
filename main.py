import flet as ft

def main(page: ft.Page):
    page.title = "Calculadora de Propinas"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    txt_total = ft.TextField(
        label="Total de la cuenta",
        value="0",
        width=250,
        text_align=ft.TextAlign.CENTER
    )

    txt_porcentaje = ft.Text(
        value="10%",
        size=18,
        weight=ft.FontWeight.BOLD
    )

    txt_propina = ft.TextField(
        label="Propina calculada",
        value="0",
        width=250,
        read_only=True,
        text_align=ft.TextAlign.CENTER
    )

    def calcular_propina():
        try:
            total = float(txt_total.value)
            porcentaje = slider.value
            propina = total * (porcentaje / 100)
            txt_propina.value = str(round(propina, 2))
            page.update()
        except:
            txt_propina.value = "Error"
            page.update()

    def slider_cambio(e):
        txt_porcentaje.value = f"{int(slider.value)}%"
        calcular_propina()

    slider = ft.Slider(
        min=5,
        max=25,
        divisions=7,
        value=10,
        label="{value}%",
        width=300,
        on_change=slider_cambio
    )

    page.add(
        ft.Container(
            content=ft.Column(
                [
                    txt_total,
                    ft.Text("Selecciona el porcentaje"),
                    slider,
                    txt_porcentaje,
                    txt_propina
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=20,
            ),
            alignment=ft.Alignment(0, 0),
            expand=True
        )
    )

ft.app(target=main)
