"""
chat.py

Standalone chatbot UI using CustomTkinter (ctk) and Google GenAI.

- Simple UI: API key entry, conversation textbox, input entry and send button.
- Initialize the GenAI client with an API key (env var GOOGLE_API_KEY or enter it in the UI).
- Keeps only the chat-related logic (no dependencies on the rest of the project).
"""

import os
import json
import threading
import customtkinter as ctk
from google import genai
from google.genai.types import GenerateContentConfig

PROMPT_FILE = "promt.json"
DEFAULT_MODEL = "gemini-2.5-flash"


class ChatApp:
    def __init__(self, master=None):
        # Load system prompt
        try:
            with open(PROMPT_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            self.system_prompt = " ".join(data)
        except Exception:
            self.system_prompt = ""

        self.client = None
        self.chat = None

        # Build UI
        ctk.set_appearance_mode("dark")
        self.root = master or ctk.CTk()
        self.root.title("Chat - GenAI")
        self.root.geometry("800x600")

        top_frame = ctk.CTkFrame(self.root)
        top_frame.pack(fill="x", padx=12, pady=(12, 6))

        # API key entry
        ctk.CTkLabel(top_frame, text="API Key:").grid(row=0, column=0, padx=(0, 6))
        self.api_entry = ctk.CTkEntry(top_frame, width=420, placeholder_text="Set environment variable GOOGLE_API_KEY or paste here")
        self.api_entry.grid(row=0, column=1, padx=6)

        self.key_btn = ctk.CTkButton(top_frame, text="Init Client", command=self.init_client_from_entry)
        self.key_btn.grid(row=0, column=2, padx=6)

        self.status_label = ctk.CTkLabel(top_frame, text="Not connected", text_color="#FFA500")
        self.status_label.grid(row=0, column=3, padx=(10, 0))

        # Conversation text box
        self.conv_box = ctk.CTkTextbox(self.root, font=("Segoe UI", 13))
        self.conv_box.pack(fill="both", expand=True, padx=12, pady=6)
        self.conv_box.configure(state='disabled')

        # Input frame
        bottom_frame = ctk.CTkFrame(self.root)
        bottom_frame.pack(fill="x", padx=12, pady=(6, 12))

        self.input_entry = ctk.CTkEntry(bottom_frame, placeholder_text="Type a message and press Enter or click Send", font=("Segoe UI", 13))
        self.input_entry.pack(side="left", fill="x", expand=True, padx=(0, 8))
        self.input_entry.bind("<Return>", self.on_enter)

        send_btn = ctk.CTkButton(bottom_frame, text="Send", command=self.on_send_click)
        send_btn.pack(side="right")

        # Try to prefill API key from env
        env_key = os.environ.get("GOOGLE_API_KEY")
        if env_key:
            self.api_entry.insert(ctk.END, env_key)
            self.init_client(env_key)

    def append_message(self, prefix, text):
        self.conv_box.configure(state='normal')
        self.conv_box.insert(ctk.END, f"{prefix}: {text}\n\n")
        self.conv_box.see("end")
        self.conv_box.configure(state='disabled')

    def init_client_from_entry(self):
        key = self.api_entry.get().strip()
        if not key:
            self.status_label.configure(text="Set API key in env or paste it into the field", text_color="#FF3333")
            return
        self.init_client(key)

    def init_client(self, api_key):
        try:
            self.status_label.configure(text="Initializing...", text_color="#FFA500")
            self.root.update_idletasks()
            self.client = genai.Client(api_key=api_key)
            # Create a chat session with system instruction
            self.chat = self.client.chats.create(
                model=DEFAULT_MODEL,
                config=GenerateContentConfig(system_instruction=self.system_prompt)
            )
            self.status_label.configure(text="Connected", text_color="#00CC66")
            return True
        except Exception as e:
            self.status_label.configure(text=f"Error: {e}", text_color="#FF3333")
            return False

    def on_send_click(self):
        self.on_enter(None)

    def on_enter(self, event):
        user_input = self.input_entry.get().strip()
        if not user_input:
            return
        self.input_entry.delete(0, ctk.END)
        self.append_message("User", user_input)
        threading.Thread(target=self.fetch_response, args=(user_input,), daemon=True).start()

    def fetch_response(self, text):
        if self.chat is None:
            self.append_message("System", "No API key / client initialized. Click 'Init Client' or set GOOGLE_API_KEY.")
            return
        try:
            response = self.chat.send_message(text)
            if response is not None and getattr(response, 'text', None):
                self.append_message("Bot", response.text)
            else:
                self.append_message("Bot", "[No response received]")
        except Exception as e:
            self.append_message("Error", str(e))

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    app = ChatApp()
    app.run()
