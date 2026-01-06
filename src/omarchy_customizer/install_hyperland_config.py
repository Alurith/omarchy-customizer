from pathlib import Path


class HyprlandBindingsCustomizer:
    CONFIG_DIR = Path("~/.config/hypr").expanduser()
    CONFIG_FILE = CONFIG_DIR / "bindings.conf"
    FILE_HEADER = """
        # Personal Hyperland keybinding overrides
        # This file is sourced in hyperland.conf
        # Your custom bindings go here - safe from Omarchy updates
        """

    CUSTOM_BINDINGS: list[dict[str, str]] = [
        {
            "comment": "# Custom: Unbind Hey Calendar",
            "binding": "unbind = SUPER SHIFT, C",
        },
        {
            "comment": "# Custom: Calenndar Override",
            "binding": 'bindd = SUPER SHIFT, C, Calendar, exec, omarchy-launch-webapp "https://calendar.google.com/calendar/u/1/r"',
        },
        {"comment": "# Custom: Unbind Hey Email", "binding": "unbind = SUPER SHIFT, E"},
        {
            "comment": "# Custom Bind Google Email",
            "binding": "bindd = SUPER SHIFT, E, Email, exec, omarchy-launch-webapp 'https://gmail.com'",
        },
    ]

    def __init__(self):
        self.added_count = 0

    def _ensure_config_file_exists(self):
        if self.CONFIG_FILE.exists():
            return
        with open(self.CONFIG_FILE, mode="w") as file:
            file.write(self.FILE_HEADER)

        print(f"Created new config file: {self.CONFIG_FILE}")

    def _binding_exists(self, content: str, binding_line: str) -> bool:
        return binding_line in content

    def _append_missing_bindings(self):
        current_content = open(self.CONFIG_FILE, "r").read()

        for entry in self.CUSTOM_BINDINGS:
            if self._binding_exists(current_content, entry["binding"]):
                continue
            with open(self.CONFIG_FILE, "a") as f:
                f.writelines(["\n", entry["comment"] + "\n", entry["binding"]])
            print(f"Added: {entry['comment'].replace('# Custom: ', '').strip()}")
            self.added_count += 1

    def _summarize_result(self):
        if self.added_count == 0:
            print("All custom bindings are already up to date.")
        else:
            print(f"{self.added_count} custom binding(s) added successfully.")
            print("reload Hyperland with: hyprctl reload")

    def apply(self):
        self._ensure_config_file_exists()
        self._append_missing_bindings()
        self._summarize_result()


def main() -> None:
    HyprlandBindingsCustomizer().apply()
