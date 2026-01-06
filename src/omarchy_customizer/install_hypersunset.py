from pathlib import Path


class HyperSunsetCustomizer:
    CONFIG_DIR = Path("~/.config/hypr").expanduser()

    AUTOSTART_CONF = CONFIG_DIR / "autostart.conf"
    HYPRSUNSET_CMD = "exec-once = uwsm app -- hyprsunset"

    HYPRSUNSET_CONF = CONFIG_DIR / "hyprsunset.conf"
    NIGHT_PROFILE = """
    # Night profile
    profile {
        time = 20:00
        temperature = 4000
    }
    """.lstrip()

    def __init__(self) -> None:
        self.added_count = 0

    def _ensure_autostart_config_exists(self):
        if self.AUTOSTART_CONF.exists():
            return
        with open(self.AUTOSTART_CONF, mode="w") as file:
            file.write("")

        print(f"Created new config file: {self.AUTOSTART_CONF}")

    def _ensure_hyprsunset_config_exists(self):
        if self.HYPRSUNSET_CONF.exists():
            return
        with open(self.HYPRSUNSET_CONF, mode="w") as file:
            file.write("")

        print(f"Created new config file: {self.HYPRSUNSET_CONF}")

    def _exists(self, haystak: str, needle: str) -> bool:
        return needle in haystak

    def _append_missing_autostart(self):
        current_content = open(self.AUTOSTART_CONF, "r").read()

        if self._exists(current_content, self.HYPRSUNSET_CMD):
            return
        with open(self.AUTOSTART_CONF, "a") as f:
            f.writelines(["\n", self.HYPRSUNSET_CMD])
        print("Added: hyprsunset in autostart ")

    def _append_missing_profile(self):
        current_content = open(self.HYPRSUNSET_CONF, "r").read()

        if self._exists(current_content, self.NIGHT_PROFILE):
            return
        with open(self.HYPRSUNSET_CONF, "a") as f:
            f.writelines(["\n", self.NIGHT_PROFILE])
        print("Added: night profile in hyprsunset.conf")

    def _summarize_result(self):
        if self.added_count == 0:
            print("hyprsunset is already up to date.")
        else:
            print("hyprsunset was installed successfully.")
            print("reload Hyperland with: hyprctl reload")

    def apply(self):
        self._ensure_autostart_config_exists()
        self._ensure_hyprsunset_config_exists()
        self._append_missing_autostart()
        self._append_missing_profile()
        self._summarize_result()


def main():
    HyperSunsetCustomizer().apply()
