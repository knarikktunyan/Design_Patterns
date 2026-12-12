from abc import ABC, abstractmethod


class Editor:


    def __init__(self, text):
        self.text = text
        self.selection = (0, 0)

    def selected_text(self):
        start, end = self.selection
        return self.text[start:end]

    def replace_selection(self, replacement):
        start, end = self.selection
        self.text = self.text[:start] + replacement + self.text[end:]
        caret = start + len(replacement)
        self.selection = (caret, caret)


class Application:


    def __init__(self, editor: Editor):
        self.editor = editor
        self.clipboard = ""
        self._history = []

    def execute_command(self, command):
        if command.execute():
            self._history.append(command)

    def undo(self):
        if self._history:
            self._history.pop().undo()


class Command(ABC):
    def __init__(self, app: Application):
        self.app = app
        self.editor = app.editor

    @abstractmethod
    def execute(self):
        pass

    def save_backup(self):
        self.backup = (self.editor.text, self.editor.selection)

    def undo(self):
        self.editor.text, self.editor.selection = self.backup


class CopyCommand(Command):
    def execute(self):
        self.app.clipboard = self.editor.selected_text()
        return False


class CutCommand(Command):
    def execute(self):
        selection = self.editor.selected_text()
        if not selection:
            return False
        self.save_backup()
        self.app.clipboard = selection
        self.editor.replace_selection("")
        return True


class PasteCommand(Command):
    def execute(self):
        if not self.app.clipboard:
            return False
        self.save_backup()
        self.editor.replace_selection(self.app.clipboard)
        return True


class UndoCommand(Command):
    def execute(self):
        self.app.undo()
        return False


class Button:


    def __init__(self, action):
        self._action = action

    def click(self):
        self._action()


if __name__ == "__main__":
    editor = Editor("Hello world")
    app = Application(editor)

    def cut():
        app.execute_command(CutCommand(app))

    cut_button = Button(cut)
    shortcuts = {
        "Ctrl+C": lambda: app.execute_command(CopyCommand(app)),
        "Ctrl+X": cut,
        "Ctrl+V": lambda: app.execute_command(PasteCommand(app)),
        "Ctrl+Z": lambda: app.execute_command(UndoCommand(app)),
    }

    editor.selection = (6, 11)
    shortcuts["Ctrl+C"]()
    print(f"Copied: {app.clipboard!r}")

    cut_button.click()
    print(f"After Cut button: {editor.text!r}")
    shortcuts["Ctrl+V"]()
    print(f"After Ctrl+V: {editor.text!r}")
    shortcuts["Ctrl+Z"]()
    print(f"After Ctrl+Z: {editor.text!r}")
    shortcuts["Ctrl+Z"]()
    print(f"After second Ctrl+Z: {editor.text!r}")

    shortcuts["Ctrl+X"]()
    print(f"After Ctrl+X: {editor.text!r}")
