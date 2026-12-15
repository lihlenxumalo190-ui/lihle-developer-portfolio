import flet as ft


async def main(page: ft.Page):

    page.title = "Two-View Greeting App"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.window_width = 400
    page.window_height = 600

    # Store the entered name
    username = ""

    # Name input field
    name_field = ft.TextField(
        label="Enter your name",
        hint_text="Your name"
    )

    # Home view
    def home_view():
        return ft.View(
            route="/",
            controls=[
                ft.Text("Welcome!", size=30, weight=ft.FontWeight.BOLD),
                ft.Text("Please enter your name."),
                name_field,
                ft.Button(
                    "Continue",
                    on_click=continue_click
                )
            ]
        )

    # Greeting view
    def greeting_view():
        return ft.View(
            route="/greeting",
            controls=[
                ft.Text(
                    f"Hello, {username}!",
                    size=30,
                    weight=ft.FontWeight.BOLD
                ),
                ft.Button(
                    "Back",
                    on_click=back_click
                )
            ]
        )

    # Continue button handler
    async def continue_click(e):
        nonlocal username

        username = name_field.value.strip()

        if not username:
            dialog = ft.AlertDialog(
                title=ft.Text("Missing Name"),
                content=ft.Text("Please enter your name before continuing."),
            )
            page.show_dialog(dialog)
        else:
            await page.push_route("/greeting")

    # Back button handler
    async def back_click(e):
        await page.push_route("/")

    # Route change handler
    def route_change(e):
        page.views.clear()

        if page.route == "/":
            page.views.append(home_view())

        elif page.route == "/greeting":
            page.views.append(greeting_view())

        page.update()

    # Register route handler
    page.on_route_change = route_change

    # Load the home screen when the app starts
    route_change(None)


ft.run(main)
