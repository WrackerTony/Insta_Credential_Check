import json
import os
from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.button import MDRaisedButton, MDIconButton
from kivymd.uix.textfield import MDTextField
from kivymd.uix.dialog import MDDialog
from kivymd.uix.boxlayout import MDBoxLayout
from kivy.core.window import Window
import instaloader

Window.size = (400, 300)
ACCOUNTS_FILE = "accounts.json"

class LoginScreen(MDScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.layout = MDBoxLayout(
            orientation='vertical',
            spacing=20,
            padding=40,
            pos_hint={"center_x": 0.5, "center_y": 0.5},
            size_hint=(None, None),
            size=(400, 280)
        )

        self.username_field = MDTextField(
            hint_text="Instagram Username",
            size_hint_x=None,
            width=300,
            mode="rectangle"
        )

        pwd_layout = MDBoxLayout(size_hint_x=None, width=300, height=48)

        self.password_field = MDTextField(
            hint_text="Instagram Password",
            password=True,  # Show password by default
            mode="rectangle",
            size_hint_x=0.9,
        )

        self.toggle_button = MDIconButton(
            icon="eye",
            size_hint_x=0.1,
            pos_hint={"center_y": 0.5},
            on_release=self.toggle_password_visibility
        )

        pwd_layout.add_widget(self.password_field)
        pwd_layout.add_widget(self.toggle_button)

        self.login_button = MDRaisedButton(
            text="Login",
            pos_hint={"center_x": 0.5},
            on_release=self.try_login
        )

        self.layout.add_widget(self.username_field)
        self.layout.add_widget(pwd_layout)
        self.layout.add_widget(self.login_button)

        self.add_widget(self.layout)

    def toggle_password_visibility(self, instance):
        self.password_field.password = not self.password_field.password
        self.toggle_button.icon = "eye" if self.password_field.password else "eye-off"

    def try_login(self, instance):
        username = self.username_field.text.strip()
        password = self.password_field.text.strip()

        if not username or not password:
            self.show_dialog("Please enter both username and password.")
            return

        loader = instaloader.Instaloader()
        try:
            loader.login(username, password)
            self.save_account(username, password)
            self.show_dialog("Login successful!")
        except Exception:
            self.show_dialog("Login failed...")

    def show_dialog(self, message):
        dialog = MDDialog(
            title="Login Result",
            text=message,
            size_hint=(0.8, None),
            height=200
        )
        dialog.open()

    def save_account(self, username, password):
        accounts = []
        # Load existing accounts if file exists
        if os.path.exists(ACCOUNTS_FILE):
            try:
                with open(ACCOUNTS_FILE, "r") as f:
                    accounts = json.load(f)
            except json.JSONDecodeError:
                accounts = []

        # Append new account
        accounts.append({"username": username, "password": password})

        # Save back to file
        with open(ACCOUNTS_FILE, "w") as f:
            json.dump(accounts, f, indent=4)

class InstaLoginApp(MDApp):
    def build(self):
        self.theme_cls.primary_palette = "Blue"
        return LoginScreen()

if __name__ == "__main__":
    InstaLoginApp().run()